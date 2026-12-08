"use client";



import React, { useState, useEffect, useRef, useMemo } from "react";

import ReactMarkdown from "react-markdown";

import remarkGfm from "remark-gfm";

import remarkMath from "remark-math";

import rehypeKatex from "rehype-katex";

import "katex/dist/katex.min.css";

// Module-level plugin singletons to prevent ReactMarkdown from re-parsing trees on parent renders
const REMARK_PLUGINS = [remarkGfm, remarkMath];
const REHYPE_PLUGINS = [rehypeKatex];

import { Sun, Moon, Menu, Paperclip, Send, X, Plus, Edit2, User, MessageCircle, LogOut, MessageSquarePlus, AlertTriangle, Lightbulb, Check, Loader2, Sparkles, Bug } from "lucide-react";
import { APP_BUILD_TIME } from "./version";

type UserInfo = {
  id: string;
  name: string;
  email: string;
};

const BUG_CATEGORIES = [
  "Resposta incorreta ou confusa da IA",
  "Fórmula matemática ou cálculo errado",
  "Problema visual ou layout quebrado",
  "Lentidão ou tutor travou",
  "Outro problema técnico",
];

const SUGGESTION_CATEGORIES = [
  "Nova matéria ou conteúdo",
  "Nova funcionalidade no chat",
  "Melhoria no visual ou usabilidade",
  "Ideia para exercícios / flashcards",
  "Outra sugestão",
];



type Message = {

  id: string;

  role: "user" | "ai";

  text: string;

  imageUrl?: string;

};



type Session = {

  id: string;

  title: string;

};



const SUGGESTIONS = [

  "📐 Como resolver equações de 2º grau?",

  "🧪 Explique a tabela periódica",

  "📖 Resuma o livro Dom Casmurro",

  "🌍 O que causou a 1ª Guerra Mundial?"

];



const getApiBaseUrl = () => {

  if (typeof window === "undefined") return "http://127.0.0.1:8000";

  const host = window.location.hostname;

  if (host === "educamob.com.br" || host === "app.educamob.com.br") {

    return "https://api.educamob.com.br";

  }

  return "";

};



const sanitizeContent = (content: string) => {
  if (!content) return "";

  // 1. Auto-heal KaTeX double subscript error
  // Caso A: Carga elétrica com sobrescrito seguida de subscrito de estado (ex: \text{HSO}_4^-_{(aq)} -> \text{HSO}_4^-{}_{(aq)})
  let sanitized = content.replace(
    /(\^\{?[^\s_}]+\}?|\^[a-zA-Z0-9+-])_(\{?\([a-zA-Z0-9]+\)\}?|\{?[a-zA-Z0-9]+\}?)/g,
    (m, p1, p2) => p1 + "{}_" + p2
  );

  // Caso B: Subscrito duplo direto (ex: SO_4_{(aq)} -> SO_4{}_{(aq)} ou \text{SO}_4_{(aq)} -> \text{SO}_4{}_{(aq)})
  sanitized = sanitized.replace(
    /(_\{?[0-9a-zA-Z]+\}?)_(\{?\([a-zA-Z0-9]+\)\}?)/g,
    (m, p1, p2) => p1 + "{}_" + p2
  );

  // 2. Normalizar subscritos Unicode em fórmulas químicas (ex: HNO₃ -> HNO_3, H₂SO₄ -> H_2SO_4, Ca(OH)₂ -> Ca(OH)_2)
  const unicodeSubMap: Record<string, string> = {
    '₀': '_0', '₁': '_1', '₂': '_2', '₃': '_3', '₄': '_4',
    '₅': '_5', '₆': '_6', '₇': '_7', '₈': '_8', '₉': '_9'
  };
  sanitized = sanitized.replace(/([A-Z][a-z]?|\))([₀-₉]+)/g, (m, el, subs) => {
    const converted = subs.split('').map((c: string) => unicodeSubMap[c] || c).join('').replace(/_/g, '');
    return `${el}_${converted}`;
  });

  // 2.1. NORMALIZAÇÕES DE BLOCOS E PARÁGRAFOS NO TEXTO GLOBAL (ANTES DA SEGMENTAÇÃO MATH)
  // Isso impede categoricamente que blocos como Objetivo, Checagem, Importante ou Pense assim sejam picotados no primeiro '$'

  // A) Remove o jargão 'Microciclo' ou 'Miniciclo', promovendo o título limpo para ### [Título]
  sanitized = sanitized.replace(/(?:^|\n)[ \t]*(?:###\s*)?(?:Microciclo|Miniciclo)\s*(?:\d+)?[\s:—–-]*([^\n]+)(?:\n|$)/gi, "\n\n### $1\n\n");

  // B) Normaliza Objetivo de Aprendizagem isolando em parágrafo próprio
  sanitized = sanitized.replace(/(?:^|\n)[ \t]*(?:\*\*)?Objetivo:(?:\*\*)?\s*([^\n]+)/gi, "\n\n**Objetivo:** $1\n\n");

  // C) Normaliza Checagem de Compreensão isolando em parágrafo próprio
  sanitized = sanitized.replace(/(?:^|\n)[ \t]*(?:\*\*)?Checagem:(?:\*\*)?\s*([^\n]+)/gi, "\n\n**Checagem:** $1\n\n");

  // D) Normaliza Destaques Conceituais pedagógicos isolando em parágrafos próprios
  sanitized = sanitized.replace(/(?:^|\n)[ \t]*(?:\*\*)?(Pense assim:|Em outras palavras:|Importante:|Atenção:|Dica:)(?:\*\*)?\s*([^\n]+)/gi, "\n\n$1 $2\n\n");

  // E) Converte gabarito/resposta destacada em negrito no feedback para badge de confirmação (evita virar botão falso de quiz)
  sanitized = sanitized.replace(/(?:^|\n)[ \t]*\*\*([a-eA-E][\)\.][^\n*]+)\*\*(?=\n|$)/g, "\n\n✅ **Gabarito:** $1\n\n");

  // F) Remove divisórias '---' redundantes coladas antes de títulos ou checagens
  sanitized = sanitized.replace(/\n\s*---\s*\n\s*(###|\*\*Checagem:|\*\*Objetivo:)/gi, "\n\n$1");

  // G) Normaliza frases de fechamento/prompt do tutor
  sanitized = sanitized.replace(/([^\n])\n(Qual caminho você prefere|Qual opção você prefere|Fica tranquilo|Aguardo sua resposta|Qual alternativa você acha)/gi, "$1\n\n$2");

  // 2.2. SEGMENTAÇÃO: Separar blocos matemáticos ($$...$$ e $...$) e código para que o auto-heal químico
  // JAMAIS corrompa fórmulas LaTeX existentes (ex: S_0, t_0, frações e variáveis dentro de $$...$$)
  const tokenRegex = /(```[\s\S]*?```|\$\$[\s\S]*?\$\$|\$(?:\\.|[^\$\n])+\$)/g;
  const parts = sanitized.split(tokenRegex);

  for (let i = 0; i < parts.length; i++) {
    const part = parts[i];
    // Se o fragmento for código ou bloco de matemática ($$...$$ ou $...$), PRESERVA 100% INTACTO
    if (
      part.startsWith("```") ||
      part.startsWith("$$") ||
      (part.startsWith("$") && part.endsWith("$") && part.length >= 2)
    ) {
      if (!part.startsWith("```")) {
        const isDisp = part.startsWith("$$") && part.endsWith("$$");
        const delim = isDisp ? "$$" : "$";
        let innerMath = isDisp ? part.slice(2, -2) : part.slice(1, -1);
        const openCount = (innerMath.match(/(?<!\\)\{/g) || []).length;
        const closeCount = (innerMath.match(/(?<!\\)\}/g) || []).length;
        if (openCount > closeCount) {
          innerMath = innerMath + "}".repeat(openCount - closeCount);
        }
        parts[i] = delim + innerMath + delim;
      }
      continue;
    }

    // AQUI ESTAMOS EM TEXTO PLANO FORA DE MATH:
    let textPart = part;

    // A) Fórmulas em negrito contendo subscrito com underscore: **H_2S** -> $H_2S$, **H_2SO_4** -> $H_2SO_4$
    textPart = textPart.replace(/\*\*(?:\\\$)?([A-Z][a-zA-Z0-9_()+-]*_[1-9][0-9a-zA-Z]*[a-zA-Z0-9_()+-]*)(?:\\\$)?\*\*/g, (m, f) => `$${f}$`);

    // B) Fórmulas químicas em negrito com números diretos: **H2SO4** -> $H_2SO_4$, **H3PO4** -> $H_3PO_4$, **Ca(OH)2** -> $Ca(OH)_2$
    textPart = textPart.replace(/\*\*([A-Z][a-z]?(?:\([A-Za-z]+\))?\d+(?:[A-Z][a-z]?\d*|\([A-Za-z]+\)\d*)*)\*\*/g, (m, f) => {
      if (/^\d+[ºª]/.test(f)) return m;
      const latexForm = f.replace(/([A-Z][a-z]?|\))(\d+)/g, '$1_$2');
      return `$${latexForm}$`;
    });

    // C) Fórmulas químicas comuns conhecidas em negrito: **HI**, **HF**, **HCl**, **HBr**, **NaCl**, etc. -> $HI$, $HF$, etc.
    textPart = textPart.replace(/\*\*(H[IF]|HCl|HBr|HCN|NaCl|NaOH|KOH|KCl|CO_2|H_2O|NH_3|CH_4)\*\*/g, (m, f) => `$${f}$`);

    // D) Fórmulas químicas soltas com subscrito com underscore fora de math
    textPart = textPart.replace(/(?<!\$|\w)([A-Z][a-z]?(?:\([A-Za-z]+\))?_[1-9]\d*(?:[A-Z][a-z]?(?:_[1-9]\d*)?|\([A-Za-z]+\)(?:_[1-9]\d*)?)*)(?!\$|\w)/g, (m, f) => `$${f}$`);

    // E) Quebra de alternativas de múltipla escolha para ficarem uma por linha
    textPart = textPart.replace(/([:?.\$!])[ \t]*([aA]\))(?=[ \t]+\S)/g, '$1\n\n$2');
    textPart = textPart.replace(/(respectivamente|abaixo|seguir)[ \t]*:?[ \t]*([aA]\))(?=[ \t]+\S)/gi, '$1:\n\n$2');
    textPart = textPart.replace(/([^\n])[ \t]+([b-eB-E]\))(?=[ \t]+\S)/g, '$1\n\n$2');

    // Normaliza opções de menu em negrito: 1. **Tirar Dúvidas (texto/imagem) 💬** -> 1. Tirar Dúvidas (texto/imagem) 💬
    textPart = textPart.replace(/(?:^|\n)([1-6])[\.\)\-]?\s*\*\*([^\*\n]+)\*\*/gi, (m, n, rest) => `\n\n${n}. ${rest}`);

    // Normaliza opções das 6 Trilhas mesmo que venham SEM numeração, com numerações variadas ou com emojis colados
    textPart = textPart.replace(/(?:^|\n)[ \t]*(?:\d+[\.\)\-]?\s*|\d+\uFE0F?\u20E3\s*)?(?:Tirar?\s+D[úu]vidas(?:\s*\(texto\/imagem\))?|Enviar\s+quest[ãa]o)\s*(?:💬|🖼️)?/gi, "\n\n1\uFE0F\u20E3 Tirar Dúvidas (texto/imagem) 💬");
    textPart = textPart.replace(/(?:^|\n)[ \t]*(?:\d+[\.\)\-]?\s*|\d+\uFE0F?\u20E3\s*)?(?:Leia\s+e\s+Aprenda|Estudo\s+Dirigido|Aprender)\s*📚?/gi, "\n\n2\uFE0F\u20E3 Leia e Aprenda 📚");
    textPart = textPart.replace(/(?:^|\n)[ \t]*(?:\d+[\.\)\-]?\s*|\d+\uFE0F?\u20E3\s*)?(?:Resumo)\s*🧠?/gi, "\n\n3\uFE0F\u20E3 Resumo 🧠");
    textPart = textPart.replace(/(?:^|\n)[ \t]*(?:\d+[\.\)\-]?\s*|\d+\uFE0F?\u20E3\s*)?(?:Flashcards)\s*🃏?/gi, "\n\n4\uFE0F\u20E3 Flashcards 🃏");
    textPart = textPart.replace(/(?:^|\n)[ \t]*(?:\d+[\.\)\-]?\s*|\d+\uFE0F?\u20E3\s*)?(?:Lista\s+de\s+Exerc[íi]cios|Praticar)\s*📝?/gi, "\n\n5\uFE0F\u20E3 Lista de Exercícios 📝");
    textPart = textPart.replace(/(?:^|\n)[ \t]*(?:\d+[\.\)\-]?\s*|\d+\uFE0F?\u20E3\s*)?(?:Finalizar)\s*⏸️?/gi, "\n\n6\uFE0F\u20E3 Finalizar ⏸️");

    // Garante que opções numeradas do menu (1. Tirar Dúvidas..., 2. Leia e Aprenda...) ou keycaps (1️⃣, 2️⃣...) sempre fiquem com badge e parágrafos separados (\n\n)
    textPart = textPart.replace(/(?:^|\n)([1-6])[\.\)\-]?\s*(?=(?:Tirar?\s+D[úu]vidas|Leia\s+e\s+Aprenda|Estudo\s+Dirigido|Aprender|Resumo|Flashcards|Lista\s+de\s+Exerc[íi]cios|Praticar|Finalizar))/gi, (match, num) => `\n\n${num}\uFE0F\u20E3 `);
    textPart = textPart.replace(/([^\n])\n?(([0-9]|10)\uFE0F?\u20E3)/g, "$1\n\n$2");
    textPart = textPart.replace(/(([0-9]|10)\uFE0F?\u20E3[^\n]+)\n([^\n0-9])/g, "$1\n\n$3");

    // Isolamento defensivo de títulos Markdown (#, ##, ###, ####) com linhas em branco
    textPart = textPart.replace(/([^\n])\n(#{1,4}\s+[^\n]+)/g, "$1\n\n$2");
    textPart = textPart.replace(/(#{1,4}\s+[^\n]+)\n([^\n#])/g, "$1\n\n$2");

    parts[i] = textPart;
  }

  sanitized = parts.join("");

  // 3. Processamento linha a linha para isolamento perfeito de blocos KaTeX Display e alternativas
  const lines = sanitized.split("\n");
  const processedLines: string[] = [];

  for (let i = 0; i < lines.length; i++) {
    const line = lines[i];
    const trimmed = line.trim();

    // Se for linha de tabela Markdown (| ... |), preserva 100% intacta com equações inline
    // Higieniza barras invertidas soltas usadas como separador de títulos (ex: "| Evento A \ B |" -> "| Evento A / B |")
    if (trimmed.startsWith("|") && trimmed.includes("|", 1)) {
      const safeTableLine = line.replace(/\s+\\\s+/g, " / ");
      processedLines.push(safeTableLine);
      continue;
    }

    // Se a linha for uma das opções do Menu de Trilhas (1️⃣ Tirar Dúvidas... 6️⃣ Finalizar)
    const trilhaRegex = /^[ \t]*[1-6]\uFE0F?\u20E3/;
    if (trilhaRegex.test(trimmed)) {
      if (processedLines.length > 0 && processedLines[processedLines.length - 1].trim() !== "") {
        processedLines.push("");
      }
      processedLines.push(line);
      processedLines.push("");
      continue;
    }

    // Se a linha for uma alternativa de múltipla escolha (ex: "a) 18 e 4,5." ou "b) 4,5 e 18.")
    const altRegex = /^[ \t]*[a-eA-E][\)\.]/;
    const promptRegex = /^(?:Qual [eé]|Aguardo|Envie|Digite|Responda|Fica tranquilo)/i;

    if (altRegex.test(trimmed)) {
      if (processedLines.length > 0 && processedLines[processedLines.length - 1].trim() !== "") {
        processedLines.push("");
      }
      processedLines.push(line);
      processedLines.push("");
      continue;
    }

    if (promptRegex.test(trimmed)) {
      if (processedLines.length > 0 && processedLines[processedLines.length - 1].trim() !== "") {
        processedLines.push("");
      }
      processedLines.push(line);
      continue;
    }

    // Caso 1: Linha que contém $$...$$ em linha única (ex: "  $$HA_{(aq)} \rightarrow H^+_{(aq)} + A^-_{(aq)}$$")
    const singleLineBlockMath = /^(\s*)\$\$(.+?)\$\$(\s*)$/;
    const matchBlock = line.match(singleLineBlockMath);
    if (matchBlock) {
      const indent = matchBlock[1] || "";
      const mathContent = matchBlock[2].trim();
      // Quebra em bloco multi-linha com linhas em branco para garantir renderização de katex-display
      processedLines.push("");
      processedLines.push(`${indent}$$\n${indent}${mathContent}\n${indent}$$`);
      processedLines.push("");
      continue;
    }

    // Caso 2: Linha de lista com marcador contendo equação de reação ($... \to ...$)
    // ex: "- **Equação Geral:** $HA_{(aq)} \rightarrow H^+_{(aq)} + A^-_{(aq)}$"
    const listWithFormula = /^(\s*(?:[-*+]|\d+\.)\s+)(.*?)(?<!\$)\$([^\$\r\n]+?(?:\\to|\\rightarrow|\\xrightarrow|\\rightleftharpoons|\\leftrightarrow)[^\$\r\n]*?)\$(?!\$)(.*)$/;
    const matchListItem = line.match(listWithFormula);
    if (matchListItem) {
      const listMarker = matchListItem[1];
      const textBefore = matchListItem[2].trim();
      const formula = matchListItem[3].trim();
      const textAfter = matchListItem[4].trim();

      if (textBefore) {
        processedLines.push(`${listMarker}${textBefore}`);
      }
      processedLines.push("");
      processedLines.push(`  $$\n  ${formula}\n  $$`);
      processedLines.push("");
      if (textAfter) {
        processedLines.push(`  ${textAfter}`);
      }
      continue;
    }

    // Caso 3: Fórmula com seta inline solta no meio de um parágrafo normal
    const arrowRegex = /(?<!\$)\$([^\$\r\n]+?(?:\\to|\\rightarrow|\\xrightarrow|\\rightleftharpoons|\\leftrightarrow)[^\$\r\n]*?)\$(?!\$)/g;
    if (arrowRegex.test(line)) {
      arrowRegex.lastIndex = 0;
      processedLines.push("");
      processedLines.push(line.replace(arrowRegex, "\n\n$$\n$1\n$$\n\n"));
      processedLines.push("");
      continue;
    }

    processedLines.push(line);
  }

  return processedLines.join("\n");
};

const splitMessageMenu = (text: string): { content: string; menu: string | null } => {
  if (!text) return { content: "", menu: null };

  const hasMenu = (
    text.includes("1️⃣") ||
    text.includes("1. Tirar Dúvidas") ||
    text.includes("1. Tira Dúvidas") ||
    text.includes("1. Leia e Aprenda") ||
    text.includes("1. Estudo Dirigido") ||
    text.includes("1. Aprender")
  ) && (
    text.includes("6️⃣") ||
    text.includes("6. Finalizar") ||
    text.includes("7️⃣") ||
    text.includes("7. Finalizar") ||
    text.includes("Finalizar ⏸️") ||
    text.includes("Lista de Exercícios") ||
    text.includes("Tirar Dúvidas") ||
    text.includes("Leia e Aprenda") ||
    text.includes("Estudo Dirigido")
  );
  if (!hasMenu) {
    return { content: text, menu: null };
  }

  let menuIndex1 = text.indexOf("1️⃣");
  if (menuIndex1 === -1) {
    menuIndex1 = text.indexOf("1. Tirar Dúvidas");
  }
  if (menuIndex1 === -1) {
    menuIndex1 = text.indexOf("1. Tira Dúvidas");
  }
  if (menuIndex1 === -1) {
    menuIndex1 = text.indexOf("1. Leia e Aprenda");
  }
  if (menuIndex1 === -1) {
    menuIndex1 = text.indexOf("1. Estudo Dirigido");
  }
  if (menuIndex1 === -1) {
    menuIndex1 = text.indexOf("1. Aprender");
  }
  if (menuIndex1 <= 0 || menuIndex1 < 120) {
    return { content: text, menu: null };
  }

  const textBefore = text.slice(0, menuIndex1);
  let splitIndex = -1;

  const hrIndex = textBefore.lastIndexOf("\n---\n");
  if (hrIndex !== -1 && hrIndex > 100) {
    splitIndex = hrIndex;
  } else {
    const introPhrases = [
      "agora que você concluiu",
      "agora que você finalizou",
      "escolha o próximo passo",
      "se quiser continuar",
      "qual caminho você prefere",
      "como você prefere começar",
      "tema definido:"
    ];
    const lowerBefore = textBefore.toLowerCase();
    for (const phrase of introPhrases) {
      const idx = lowerBefore.lastIndexOf(phrase);
      if (idx !== -1 && idx > 100) {
        splitIndex = idx;
        break;
      }
    }
  }

  if (splitIndex === -1) {
    const doubleNewline = textBefore.lastIndexOf("\n\n");
    if (doubleNewline !== -1 && doubleNewline > 100) {
      splitIndex = doubleNewline;
    } else {
      splitIndex = menuIndex1;
    }
  }

  const mainContent = text.slice(0, splitIndex).trim();
  const rawMenu = text.slice(splitIndex).trim();
  const lines = rawMenu.split("\n");
  const cleanMenu = (lines[0] && lines[0].trim().replace(/-/g, "") === "")
    ? lines.slice(1).join("\n").trim()
    : rawMenu;

  return { content: mainContent, menu: cleanMenu };
};

const isWidescreenContent = (text: string) => {
  if (!text) return false;
  const lower = text.toLowerCase();
  
  // Detecção de Teoria, Microciclos e E-books (sempre em tela ampla widescreen para leitura confortável)
  const isTeoria = 
    lower.includes("microciclo") ||
    lower.includes("miniciclo") ||
    lower.includes("tópico") ||
    lower.includes("topico") ||
    lower.includes("objetivo:") ||
    lower.includes("checagem:") ||
    lower.includes("conexão com o mundo real") ||
    lower.includes("conexao com o mundo real") ||
    lower.includes("conceito central e fundamentos") ||
    lower.includes("atenção aos erros comuns") ||
    lower.includes("atencao aos erros comuns") ||
    text.includes("|");
    
  // Detecção de Resumir (Memorex)
  const isMemorex =
    lower.includes("visão panorâmica") ||
    lower.includes("visao panoramica") ||
    lower.includes("quadro síntese") ||
    lower.includes("quadro sintese") ||
    lower.includes("conceitos fundamentais") ||
    lower.includes("mapa conceitual completo") ||
    lower.includes("dicas de ouro");
    
  return isTeoria || isMemorex;
};



const LOADING_MESSAGES: Record<string, string[]> = {
  teoria: [
    "Consultando o acervo homologado da Educamob... 📚",
    "Preparando o próximo tópico e checagem... 🎯"
  ],
  flashcards: [
    "Preparando os cartões de recuperação ativa... 🃏",
    "Selecionando os conceitos essenciais do material... 🎯"
  ],
  memorex: [
    "Estruturando a visão panorâmica e o quadro síntese... 🧠",
    "Organizando os conceitos fundamentais do acervo... 📋",
    "Finalizando o resumo para revisão... ⚡"
  ]
};

const getTrackFromInput = (input: string, lastAiText: string = ""): "teoria" | "flashcards" | "memorex" | null => {
  if (!input) return null;
  const text = input.trim().toLowerCase();
  const isTrackMenuOnScreen = (
    lastAiText.includes("1️⃣") ||
    lastAiText.includes("1. Tirar Dúvidas") ||
    lastAiText.includes("1. Leia e Aprenda") ||
    lastAiText.includes("1. Estudo Dirigido") ||
    lastAiText.includes("1. Aprender")
  ) && (
    lastAiText.includes("6️⃣") ||
    lastAiText.includes("6. Finalizar") ||
    lastAiText.includes("7️⃣") ||
    lastAiText.includes("Finalizar")
  );
  if (!isTrackMenuOnScreen && ["1", "2", "3", "4", "5", "6"].includes(text)) {
    return null;
  }
  
  // 2. Leia e Aprenda
  if (
    text === "2" || 
    text.startsWith("2 ") || 
    text.startsWith("2.") || 
    text.includes("2️⃣") || 
    text.includes("leia e aprenda") || 
    text.includes("leia aprenda") || 
    text.includes("estudo dirigido") || 
    text.includes("aprender") || 
    text.includes("microciclo")
  ) {
    return "teoria";
  }

  // 3. Resumo
  if (
    text === "3" || 
    text.startsWith("3 ") || 
    text.startsWith("3.") || 
    text.startsWith("3-") || 
    text.includes("3️⃣") || 
    text.includes("resumo") || 
    text.includes("resumir") || 
    text.includes("memorex")
  ) {
    return "memorex";
  }

  // 4. Flashcards
  if (
    text === "4" || 
    text.startsWith("4 ") || 
    text.startsWith("4.") || 
    text.includes("4️⃣") || 
    text.includes("flashcard") || 
    text.includes("flashcards") || 
    text.includes("revisar")
  ) {
    return "flashcards";
  }
  
  return null;
};


interface ChatMessageItemProps {
  msg: Message;
  markdownComponents: any;
}

const ChatMessageItem = React.memo(function ChatMessageItem({
  msg,
  markdownComponents,
}: ChatMessageItemProps) {
  if (msg.role === "user") {
    return (
      <div
        id={`msg-${msg.id}`}
        className="w-full flex justify-end max-w-3xl"
      >
        <div className="flex gap-4 w-full flex-row-reverse">
          <div className="w-10 h-10 rounded-xl shrink-0 flex items-center justify-center bg-[var(--accent-primary)]">
            <User size={20} className="text-white" />
          </div>
          <div className="flex flex-col max-w-[85%] md:max-w-[75%] items-end">
            <div className="px-5 py-4 rounded-2xl overflow-hidden bg-[var(--accent-primary)] text-black rounded-tr-sm">
              {msg.imageUrl && (
                <img src={msg.imageUrl} alt="Anexo" className="max-w-full rounded-xl mb-3 max-h-60 object-contain" />
              )}
              <div className="whitespace-pre-wrap font-medium">{msg.text}</div>
            </div>
          </div>
        </div>
      </div>
    );
  }

  // msg.role === "ai"
  const { content: mainText, menu } = splitMessageMenu(msg.text);
  const isWide = isWidescreenContent(mainText);

  return (
    <div className="w-full flex flex-col items-center space-y-6">
      {/* 1. Janela de Leitura / Conteúdo Principal */}
      <div
        id={`msg-${msg.id}`}
        className={`w-full flex ${
          isWide
            ? "justify-start max-w-5xl md:max-w-6xl"
            : "justify-start max-w-3xl"
        }`}
      >
        <div className="flex gap-4 w-full flex-row">
          <div className="w-10 h-10 rounded-xl shrink-0 flex items-center justify-center bg-[var(--accent-primary)]">
            <img src="./owl-white.png" alt="Mob.me" className="w-6 h-6 object-contain" />
          </div>
          <div className={`flex flex-col ${
            isWide
              ? "flex-1 w-full max-w-full items-start min-w-0"
              : "max-w-[85%] md:max-w-[75%] items-start min-w-0"
          }`}>
            <div className={`
              px-5 py-4 rounded-2xl overflow-hidden
              ${isWide
                ? "bg-[var(--bg-elevated)] border border-[var(--border-subtle)] text-[var(--text-primary)] rounded-tl-sm w-full"
                : "bg-[var(--bg-elevated)] border border-[var(--border-subtle)] text-[var(--text-primary)] rounded-tl-sm"}
            `}>
              {msg.imageUrl && (
                <img src={msg.imageUrl} alt="Anexo" className="max-w-full rounded-xl mb-3 max-h-60 object-contain" />
              )}
              <div className="markdown-content prose max-w-none text-[var(--text-primary)]">
                <ReactMarkdown
                  remarkPlugins={REMARK_PLUGINS}
                  rehypePlugins={REHYPE_PLUGINS}
                  components={markdownComponents}
                >
                  {sanitizeContent(mainText)}
                </ReactMarkdown>
              </div>
            </div>
          </div>
        </div>
      </div>

      {/* 2. Janela Independente para o Super Menu após Conclusão de Seção */}
      {menu && (
        <div
          id={`msg-${msg.id}-menu`}
          className="w-full flex justify-start max-w-3xl animate-[fadeIn_0.3s_ease-in-out]"
        >
          <div className="flex gap-4 w-full flex-row">
            <div className="w-10 h-10 rounded-xl shrink-0 flex items-center justify-center bg-[var(--accent-primary)]">
              <img src="./owl-white.png" alt="Mob.me" className="w-6 h-6 object-contain" />
            </div>
            <div className="flex flex-col max-w-[85%] md:max-w-[75%] items-start min-w-0">
              <div className="px-5 py-4 rounded-2xl overflow-hidden bg-[var(--bg-elevated)] border border-[var(--border-subtle)] text-[var(--text-primary)] rounded-tl-sm">
                <div className="markdown-content prose max-w-none text-[var(--text-primary)]">
                  <ReactMarkdown
                    remarkPlugins={REMARK_PLUGINS}
                    rehypePlugins={REHYPE_PLUGINS}
                    components={markdownComponents}
                  >
                    {sanitizeContent(menu)}
                  </ReactMarkdown>
                </div>
              </div>
            </div>
          </div>
        </div>
      )}
    </div>
  );
});

// =========================================================================
// Componente de Input Desacoplado (120 FPS / Zero Lag de Digitação)
// =========================================================================
interface ChatInputAreaProps {
  isTyping: boolean;
  onSend: (text: string, imagePreview?: string | null, imageBase64?: string | null) => void;
  keyboardHeight: number;
}

const ChatInputArea = React.memo(function ChatInputArea({
  isTyping,
  onSend,
  keyboardHeight,
}: ChatInputAreaProps) {
  const [text, setText] = useState("");
  const [imagePreview, setImagePreview] = useState<string | null>(null);
  const [imageBase64, setImageBase64] = useState<string | null>(null);
  const textareaRef = useRef<HTMLTextAreaElement>(null);
  const fileInputRef = useRef<HTMLInputElement>(null);

  useEffect(() => {
    if (!isTyping && typeof window !== "undefined" && window.innerWidth >= 768) {
      textareaRef.current?.focus();
    }
  }, [isTyping]);

  const handleInputChange = (e: React.ChangeEvent<HTMLTextAreaElement>) => {
    setText(e.target.value);
    const target = e.target;
    target.style.height = "auto";
    target.style.height = `${Math.min(target.scrollHeight, 160)}px`;
  };

  const handleKeyDown = (e: React.KeyboardEvent<HTMLTextAreaElement>) => {
    if (e.key === "Enter" && !e.shiftKey) {
      e.preventDefault();
      if (!isTyping) {
        handleSubmit();
      }
    }
  };

  const handleImageUpload = (e: React.ChangeEvent<HTMLInputElement>) => {
    const file = e.target.files?.[0];
    if (!file) return;

    const reader = new FileReader();
    reader.onload = () => {
      const result = reader.result as string;
      setImagePreview(result);
      setImageBase64(result.split(",")[1]);
    };
    reader.readAsDataURL(file);
    e.target.value = "";
  };

  const handlePaste = (e: React.ClipboardEvent<HTMLTextAreaElement>) => {
    const items = e.clipboardData?.items;
    if (!items || items.length === 0) return;

    for (let i = 0; i < items.length; i++) {
      if (items[i].type.indexOf("image") !== -1) {
        const file = items[i].getAsFile();
        if (!file) continue;

        const reader = new FileReader();
        reader.onload = () => {
          const result = reader.result as string;
          setImagePreview(result);
          setImageBase64(result.split(",")[1]);
        };
        reader.readAsDataURL(file);
        break;
      }
    }
  };

  const removeImage = () => {
    setImagePreview(null);
    setImageBase64(null);
  };

  const handleSubmit = () => {
    if ((!text.trim() && !imageBase64) || isTyping) return;
    onSend(text, imagePreview, imageBase64);
    setText("");
    setImagePreview(null);
    setImageBase64(null);
    if (textareaRef.current) {
      textareaRef.current.style.height = "auto";
    }
  };

  return (
    <footer
      className="fixed bottom-0 left-0 right-0 md:left-[280px] bg-[var(--bg-primary)] pt-3 pb-3 px-4 flex flex-col items-center shadow-[0_-10px_40px_rgba(0,0,0,0.1)] z-20 transition-transform duration-150 ease-out"
      style={{ transform: `translateY(-${keyboardHeight}px)` }}
    >
      <div className="w-full max-w-4xl flex flex-col relative">
        {imagePreview && (
          <div className="absolute bottom-full mb-3 left-4 p-2 bg-[var(--bg-elevated)] border border-[var(--border-medium)] rounded-xl shadow-lg w-24 h-24 group">
            <img src={imagePreview} alt="Preview" className="w-full h-full object-cover rounded-lg" />
            <button
              type="button"
              onClick={removeImage}
              className="absolute -top-2 -right-2 w-6 h-6 bg-red-500 rounded-full flex items-center justify-center text-white opacity-0 group-hover:opacity-100 transition-opacity"
            >
              <X size={12} />
            </button>
          </div>
        )}

        <form
          onSubmit={(e) => {
            e.preventDefault();
            handleSubmit();
          }}
          className="flex items-end gap-2 p-1.5 bg-[var(--bg-input)] border border-[var(--border-medium)] rounded-3xl shadow-sm focus-within:border-[var(--accent-primary)] transition-all"
        >
          <input
            type="file"
            accept="image/*"
            className="hidden"
            ref={fileInputRef}
            onChange={handleImageUpload}
          />

          <button
            type="button"
            onClick={() => fileInputRef.current?.click()}
            className="p-3 text-[var(--text-muted)] hover:text-[var(--text-primary)] transition-colors shrink-0 mb-0.5"
            title="Anexar imagem"
          >
            <Paperclip size={20} />
          </button>

          <textarea
            ref={textareaRef}
            rows={1}
            value={text}
            onChange={handleInputChange}
            onKeyDown={handleKeyDown}
            onPaste={handlePaste}
            placeholder={isTyping ? "Mob.me pensando..." : "Digite sua dúvida ou envie uma foto..."}
            className="flex-1 max-h-40 bg-transparent text-[var(--text-primary)] placeholder:text-[var(--text-muted)] resize-none py-3.5 px-2 outline-none"
            style={{ fieldSizing: "content" } as any}
          />

          <button
            type="submit"
            disabled={isTyping || (!text.trim() && !imageBase64)}
            className="p-3.5 rounded-full shrink-0 transition-colors bg-[var(--accent-primary)] text-white disabled:opacity-50 disabled:cursor-not-allowed m-0.5 shadow-md"
            title="Enviar mensagem"
          >
            <Send size={18} />
          </button>
        </form>

        <p className="text-center text-xs text-[var(--text-muted)] mt-2">
          Eu sei muito e sigo estudando, mas não sou perfeita. Se você desconfiar da minha resposta, fale com seu professor(a) da Educamob.
        </p>
      </div>
    </footer>
  );
});

export default function ChatApp() {

  const [theme, setTheme] = useState<"light" | "dark">("dark");

  const [isSidebarOpen, setIsSidebarOpen] = useState(false);

  const [messages, setMessages] = useState<Message[]>([]);

  const [isTyping, setIsTyping] = useState(false);
  const [loadingTrack, setLoadingTrack] = useState<"teoria" | "flashcards" | "memorex" | null>(null);
  const [loadingMessageIndex, setLoadingMessageIndex] = useState<number>(0);

  useEffect(() => {
    if (!isTyping || !loadingTrack || !LOADING_MESSAGES[loadingTrack]) {
      setLoadingMessageIndex(0);
      return;
    }
    const list = LOADING_MESSAGES[loadingTrack];
    const interval = setInterval(() => {
      setLoadingMessageIndex(prev => (prev + 1) % list.length);
    }, 3000); // Exatos 3 segundos por mensagem
    return () => clearInterval(interval);
  }, [isTyping, loadingTrack]);

  const [sessions, setSessions] = useState<Session[]>([]);

  const [currentSessionId, setCurrentSessionId] = useState<string | null>(null);

  const [editingSessionId, setEditingSessionId] = useState<string | null>(null);

  const [editTitle, setEditTitle] = useState("");



  const messagesEndRef = useRef<HTMLDivElement>(null);

  const isStreamingRef = useRef<boolean>(false);

  const isTypingRef = useRef(isTyping);
  useEffect(() => {
    isTypingRef.current = isTyping;
  }, [isTyping]);



  const [isLoadingHistory, setIsLoadingHistory] = useState(false);

  const [keyboardHeight, setKeyboardHeight] = useState(0);

  // --- Auth & User State ---
  const [currentUser, setCurrentUser] = useState<UserInfo>({
    id: "00000000-0000-0000-0000-000000000001",
    name: "Estudante",
    email: ""
  });
  const [isLogoutModalOpen, setIsLogoutModalOpen] = useState(false);

  // --- Feedback & Report State ---
  const [isFeedbackModalOpen, setIsFeedbackModalOpen] = useState(false);
  const [feedbackType, setFeedbackType] = useState<"bug" | "suggestion">("bug");
  const [feedbackCategory, setFeedbackCategory] = useState(BUG_CATEGORIES[0]);
  const [feedbackDescription, setFeedbackDescription] = useState("");
  const [includeContext, setIncludeContext] = useState(true);
  const [isSendingFeedback, setIsSendingFeedback] = useState(false);
  const [feedbackSentSuccess, setFeedbackSentSuccess] = useState(false);
  const [feedbackError, setFeedbackError] = useState<string | null>(null);

  // --- Camada 2: Sentinela de Versão e Auto-Atualização em Background ---
  const [hasNewVersion, setHasNewVersion] = useState(false);

  useEffect(() => {
    let isChecking = false;
    const checkVersion = async () => {
      if (isChecking) return;
      isChecking = true;
      try {
        const res = await fetch(`./version.json?t=${Date.now()}`, {
          cache: "no-store",
          headers: { "Cache-Control": "no-cache" }
        });
        if (res.ok) {
          const data = await res.json();
          if (data.buildTime && data.buildTime > APP_BUILD_TIME) {
            console.log(`[VersionWatcher] Nova versao detectada (${data.buildTime} > ${APP_BUILD_TIME})`);
            setHasNewVersion(true);
          }
        }
      } catch (err) {
        // Silently ignore network hiccup
      } finally {
        isChecking = false;
      }
    };

    // 1. Checa a cada 3 minutos em background
    const interval = setInterval(checkVersion, 3 * 60 * 1000);

    // 2. Checa imediatamente ao voltar para a aba da Mob.me
    const handleVisibilityChange = () => {
      if (document.visibilityState === "visible") {
        checkVersion();
      }
    };
    document.addEventListener("visibilitychange", handleVisibilityChange);

    return () => {
      clearInterval(interval);
      document.removeEventListener("visibilitychange", handleVisibilityChange);
    };
  }, []);



  useEffect(() => {

    // Check if device is iOS

    const isIOS = /iPad|iPhone|iPod/.test(navigator.userAgent) || (navigator.platform === 'MacIntel' && navigator.maxTouchPoints > 1);

    

    const handleViewportChange = () => {

      if (window.visualViewport) {

        if (isIOS) {

          const layoutH = window.innerHeight;

          const visualH = window.visualViewport.height;

          const diff = layoutH - visualH;

          setKeyboardHeight(diff > 50 ? diff : 0);

          if (window.scrollY > 0) {

            window.scrollTo(0, 0);

          }

        } else {

          // On Android, layout viewport resizes natively, so we don't need translateY hacks.

          // Just ensure scroll stays at 0.

          setKeyboardHeight(0);

          if (window.scrollY > 0) {

            window.scrollTo(0, 0);

          }

        }

      }

    };

    window.visualViewport?.addEventListener('resize', handleViewportChange);

    window.visualViewport?.addEventListener('scroll', handleViewportChange);

    window.addEventListener('resize', handleViewportChange);

    return () => {

      window.visualViewport?.removeEventListener('resize', handleViewportChange);

      window.visualViewport?.removeEventListener('scroll', handleViewportChange);

      window.removeEventListener('resize', handleViewportChange);

    };

  }, []);



  useEffect(() => {

    // Initialize theme from localStorage or default to dark

    const stored = localStorage.getItem("educamob_theme") as "light" | "dark" | null;

    if (stored === "light") {

      setTheme("light");

      document.documentElement.removeAttribute("data-theme");

    } else {

      setTheme("dark");

      document.documentElement.setAttribute("data-theme", "dark");

    }

  }, []);



  useEffect(() => {

    const fetchCloudSessions = async () => {

      try {

        const userId = await getUserId();

        

        const API_BASE = getApiBaseUrl();

        

        const res = await fetch(`${API_BASE}/api/sessions/${userId}`);

        if (res.ok) {

          const data = await res.json();

          // Transform backend format to frontend format

          const formattedSessions: Session[] = data.sessions.map((s: any) => ({

            id: s.id,

            title: s.title || "Conversa",

            date: new Date(s.created_at).getTime(),

            messages: []

          }));

          

          setSessions(formattedSessions);

          

          if (formattedSessions.length > 0) {

            loadSession(formattedSessions[0].id);

          } else {

            startNewSession();

          }

        } else {

          console.error("API retornou erro ao buscar sessões");

          startNewSession();

        }

      } catch (e) {

        console.error("Erro ao buscar sessões na nuvem:", e);

        startNewSession();

      }

    };

    

    fetchCloudSessions();

  }, []);



  const startNewSession = () => {
    // Se uma nova versao foi disponibilizada no servidor, atualiza silenciosamente ao criar nova conversa
    if (hasNewVersion) {
      window.location.reload();
      return;
    }

    setCurrentSessionId(null);
    setMessages([]);

    if (typeof window !== "undefined" && window.innerWidth >= 768) {
      setTimeout(() => {
        const el = document.querySelector("textarea");
        if (el) el.focus();
      }, 50);
    }
  };

  const loadSession = async (id: string) => {
    // Se uma nova versao foi disponibilizada, atualiza ao trocar de conversa
    if (hasNewVersion) {
      window.location.reload();
      return;
    }

    setCurrentSessionId(id);
    setIsSidebarOpen(false);
    setIsLoadingHistory(true);

    

    try {

      const API_BASE = getApiBaseUrl();

      const res = await fetch(`${API_BASE}/api/chat/${id}`);

      if (res.ok) {

        const data = await res.json();

        const formattedMessages: Message[] = data.history.map((msg: any) => ({

          id: msg.id || Date.now().toString() + Math.random(),

          role: msg.role,

          text: msg.content

        }));

        setMessages(formattedMessages);
        setTimeout(() => {
          messagesEndRef.current?.scrollIntoView({ behavior: "auto" });
        }, 100);
      }

    } catch (e) {

      console.error("Erro ao buscar mensagens:", e);

    } finally {

      setIsLoadingHistory(false);

    }

  };



  const deleteSession = (e: React.MouseEvent, id: string) => {

    e.stopPropagation();

    // Apenas oculta visualmente (Opcionalmente, implementar DELETE na API)

    setSessions(prev => {

      const updated = prev.filter(s => s.id !== id);

      if (currentSessionId === id) {

        if (updated.length > 0) {

          loadSession(updated[0].id);

        } else {

          startNewSession();

        }

      }

      return updated;

    });

  };



  const toggleTheme = () => {

    const newTheme = theme === "dark" ? "light" : "dark";

    setTheme(newTheme);

    localStorage.setItem("educamob_theme", newTheme);

    if (newTheme === "dark") {

      document.documentElement.setAttribute("data-theme", "dark");

    } else {

      document.documentElement.removeAttribute("data-theme");

    }

  };



  useEffect(() => {
    if (isStreamingRef.current) {
      messagesEndRef.current?.scrollIntoView({ behavior: "smooth" });
    }
  }, [messages, isTyping]);







  const getUserId = async () => {
    try {
      // @ts-ignore
      const client = window.supabase || window.supabaseClient;
      if (client && client.auth) {
        const { data } = await client.auth.getSession();
        if (data?.session?.user) {
          const u = data.session.user;
          const name = u.user_metadata?.full_name || u.user_metadata?.name || (u.email ? u.email.split('@')[0] : "Estudante");
          setCurrentUser({ id: u.id, name, email: u.email || "" });
          return u.id;
        }
      }

      const token = localStorage.getItem("sb-jaaiyectjtmlymcjzgpb-auth-token") || localStorage.getItem("sb-fwmbmtmnwlxwbaxzrldp-auth-token");
      if (token) {
        const parsed = JSON.parse(token);
        if (parsed?.user?.id) {
          const u = parsed.user;
          const name = u.user_metadata?.full_name || u.user_metadata?.name || (u.email ? u.email.split('@')[0] : "Estudante");
          setCurrentUser({ id: u.id, name, email: u.email || "" });
          return u.id;
        }
      }
    } catch (e) {
      console.error("Erro auth", e);
    }
    return "00000000-0000-0000-0000-000000000001";
  };

  const handleLogout = async () => {
    try {
      // @ts-ignore
      if (window.supabase?.auth) {
        // @ts-ignore
        await window.supabase.auth.signOut();
      }
      // @ts-ignore
      if (window.supabaseClient?.auth) {
        // @ts-ignore
        await window.supabaseClient.auth.signOut();
      }
    } catch (err) {
      console.error("Erro ao sair:", err);
    }

    try {
      const keysToRemove: string[] = [];
      for (let i = 0; i < localStorage.length; i++) {
        const k = localStorage.key(i);
        if (k && (k.startsWith("sb-") || k.includes("supabase.auth.token"))) {
          keysToRemove.push(k);
        }
      }
      keysToRemove.forEach(k => localStorage.removeItem(k));
    } catch (e) {}

    if (typeof window !== "undefined") {
      if (window.location.pathname.includes("/apps/mobme")) {
        window.location.href = "../login/index.html";
      } else {
        window.location.href = "/apps/login/index.html";
      }
    }
  };

  const handleSendFeedback = async () => {
    if (!feedbackDescription.trim()) {
      setFeedbackError("Por favor, descreva seu relato antes de enviar.");
      return;
    }
    setFeedbackError(null);
    setIsSendingFeedback(true);

    let lastAssistantMsg = "";
    if (includeContext && messages.length > 0) {
      const last = [...messages].reverse().find(m => m.role === "ai");
      if (last) {
        lastAssistantMsg = last.text.substring(0, 300);
      }
    }

    const payload = {
      type: feedbackType,
      category: feedbackCategory,
      description: feedbackDescription.trim(),
      user_id: currentUser.id,
      user_name: currentUser.name,
      user_email: currentUser.email,
      session_id: currentSessionId,
      last_message: includeContext ? lastAssistantMsg : null,
      metadata: {
        url: typeof window !== "undefined" ? window.location.href : "",
        userAgent: typeof navigator !== "undefined" ? navigator.userAgent : "",
        messagesCount: messages.length,
        timestamp: new Date().toISOString(),
        screenResolution: typeof window !== "undefined" ? `${window.innerWidth}x${window.innerHeight}` : ""
      }
    };

    try {
      const API_BASE = getApiBaseUrl();
      const res = await fetch(`${API_BASE}/api/feedback`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(payload),
      });

      if (res.ok) {
        setFeedbackSentSuccess(true);
        setTimeout(() => {
          setIsFeedbackModalOpen(false);
          setFeedbackSentSuccess(false);
          setFeedbackDescription("");
        }, 2200);
      } else {
        await tryFallbackFeedback(payload);
      }
    } catch (err) {
      console.warn("API de feedback indisponível, acionando fallback:", err);
      await tryFallbackFeedback(payload);
    } finally {
      setIsSendingFeedback(false);
    }
  };

  const tryFallbackFeedback = async (payload: any) => {
    try {
      // @ts-ignore
      const client = window.supabaseClient || window.supabase;
      if (client && client.from) {
        await client.from("feedback_reports").insert([payload]);
      }
    } catch (e) {
      try {
        const stored = JSON.parse(localStorage.getItem("offline_feedbacks") || "[]");
        stored.push(payload);
        localStorage.setItem("offline_feedbacks", JSON.stringify(stored));
      } catch (lsErr) {}
    }
    setFeedbackSentSuccess(true);
    setTimeout(() => {
      setIsFeedbackModalOpen(false);
      setFeedbackSentSuccess(false);
      setFeedbackDescription("");
    }, 2200);
  };



  const handleSend = async (
    textToSend: string,
    imgPreview?: string | null,
    imgB64?: string | null
  ) => {

    if (!textToSend.trim() && !imgB64) return;

    if (isTyping) return;



    const newUserMsg: Message = {

      id: Date.now().toString(),

      role: "user",

      text: textToSend,

      imageUrl: imgPreview || undefined

    };



    setMessages(prev => [...prev, newUserMsg]);

    const b64ToSend = imgB64 || null;

    const sendTimestamp = Date.now();
    const lastAiMsg = [...messages].reverse().find(m => m.role === "ai")?.text || "";
    const track = getTrackFromInput(textToSend, lastAiMsg);
    setLoadingTrack(track);
    setLoadingMessageIndex(0);
    setIsTyping(true);
    isStreamingRef.current = true;
    setTimeout(() => {
      messagesEndRef.current?.scrollIntoView({ behavior: "smooth" });
    }, 50);

    // Janela mínima de 6s (2 mensagens completas de 3s cada) APENAS para Bora Ler, Flashcards e Memorex
    const minLoadingDuration = track ? 6000 : 0;



    const abortController = new AbortController();
    let hasReceivedFirstChunk = false;
    const timeoutId = setTimeout(() => {
      if (!hasReceivedFirstChunk) {
        abortController.abort();
      }
    }, 30000); // 30s timeout resiliente para redes móveis e RAG

    try {

      const userId = await getUserId();

      

      const payload = {

        message: textToSend,

        session_id: currentSessionId,

        user_id: userId,

        image_base64: b64ToSend

      };



      const API_BASE = getApiBaseUrl();

      const response = await fetch(`${API_BASE}/api/chat`, {

        method: "POST",

        headers: { "Content-Type": "application/json" },

        body: JSON.stringify(payload),

        signal: abortController.signal

      });



      if (!response.ok) throw new Error("Erro na API");



      const reader = response.body?.getReader();

      const decoder = new TextDecoder("utf-8");

      

      let aiResponseText = "";

      const aiMsgId = (Date.now() + 1).toString();

      

      let buffer = "";
      let isFirstChunk = true;
      let lastRenderTime = 0;

      while (reader) {
        const { done, value } = await reader.read();
        if (done) break;

        buffer += decoder.decode(value, { stream: true });
        const lines = buffer.split("\n\n");
        buffer = lines.pop() || "";

        let hasNewChunkInBatch = false;

        for (const line of lines) {
          if (line.startsWith("data: ")) {
            const dataStr = line.slice(6);
            if (dataStr === "[DONE]") continue;

            try {
              const data = JSON.parse(dataStr);
              if (data.session_id && !currentSessionId) {
                setCurrentSessionId(data.session_id);
                setSessions(prev => {
                  if (!prev.find(s => s.id === data.session_id)) {
                    return [{ id: data.session_id, title: textToSend.substring(0, 30) + "..." }, ...prev];
                  }
                  return prev;
                });
              }
              if (data.error) throw new Error(data.error);
              if (data.chunk) {
                aiResponseText += data.chunk;
                hasNewChunkInBatch = true;
              }
            } catch (e) {
              console.error("Parse SSE error", e);
            }
          }
        }

        if (hasNewChunkInBatch) {
          if (isFirstChunk) {
            isFirstChunk = false;
            hasReceivedFirstChunk = true;
            clearTimeout(timeoutId);
            const elapsed = Date.now() - sendTimestamp;
            const waitTime = Math.max(0, minLoadingDuration - elapsed);
            if (waitTime > 0) {
              await new Promise(resolve => setTimeout(resolve, waitTime));
            }
            // Desativa o scroll para o fundo ANTES de montar a resposta da IA:
            // ancora a tela imediatamente no TOPO da resposta (Seção 1) para leitura imediata aos ~6s!
            isStreamingRef.current = false;
            setIsTyping(false);
            React.startTransition(() => {
              setMessages(prev => [...prev, { id: aiMsgId, role: "ai", text: aiResponseText }]);
            });
            lastRenderTime = Date.now();
            setTimeout(() => {
              const el = document.getElementById(`msg-${aiMsgId}`);
              if (el) {
                el.scrollIntoView({ behavior: "smooth", block: "start" });
              }
            }, 80);
          } else {
            const now = Date.now();
            if (now - lastRenderTime >= 80) {
              lastRenderTime = now;
              React.startTransition(() => {
                setMessages(prev =>
                  prev.map(msg => msg.id === aiMsgId ? { ...msg, text: aiResponseText } : msg)
                );
              });
            }
          }
        }
      }

      // Flush final garantido ao término do stream (sem puxar o scroll caso o aluno já esteja lendo)
      isStreamingRef.current = false;
      if (!isFirstChunk) {
        React.startTransition(() => {
          setMessages(prev =>
            prev.map(msg => msg.id === aiMsgId ? { ...msg, text: aiResponseText } : msg)
          );
        });
      } else {
        // Trava final anti-vácuo no cliente: se a conexão fechar sem nenhum chunk
        setMessages(prev => [
          ...prev,
          {
            id: aiMsgId,
            role: "ai",
            text: "⚠️ Não foi possível obter uma resposta neste momento. Por favor, tente enviar sua mensagem novamente!"
          }
        ]);
      }

    } catch (e: any) {
      clearTimeout(timeoutId);
      const isTimeout = e.name === "AbortError" || abortController.signal.aborted;
      const errorMsg = isTimeout 
        ? "⚠️ A resposta demorou um pouco além do esperado. Por favor, tente enviar novamente."
        : (e.message.includes("logado") ? `⚠️ Ops! ${e.message}` : `⚠️ DEBUG ERROR: ${e.message}`);

      setMessages(prev => [...prev, { id: Date.now().toString(), role: "ai", text: errorMsg }]);

    } finally {
      isStreamingRef.current = false;
      setIsTyping(false);
    }

  };

  const handleSendRef = useRef(handleSend);
  useEffect(() => {
    handleSendRef.current = handleSend;
  }, [handleSend]);



  const markdownComponents = useMemo(() => {
  // Transforma emojis de nmeros em quadradinhos laranjas com glassmorphism sofisticado
  const renderWithBadges = (text: string) => {
    if (typeof text !== "string") return text;
    const regex = /([0-9]|10)\uFE0F?\u20E3/g;
    const parts = text.split(regex);
    if (parts.length === 1) return text;

    const result: (string | React.ReactNode)[] = [];
    for (let i = 0; i < parts.length; i++) {
      let part = parts[i];
      if (i % 2 === 1) {
        const num = part;
        result.push(
          <button
            key={i}
            type="button"
            className="orange-badge"
            title={`Selecionar opção ${num}`}
            style={{
              backgroundColor: "#ff6b00",
              color: theme === "dark" ? "#ffffff" : "#000000"
            }}
            onClick={(e) => {
              e.stopPropagation();
              if (!isTypingRef.current) {
                // Se o texto circundante for explicitamente uma trilha do menu principal, envia o comando com rótulo
                const isTrackMenu = /Tirar?\s+D[úu]vidas|Leia\s+e\s+Aprenda|Estudo\s+Dirigido|Aprender|Resumo|Flashcards|Lista\s+de\s+Exerc[íi]cios|Praticar|Finalizar/i.test(text);
                if (isTrackMenu) {
                  const trackLabels: Record<string, string> = {
                    "1": "1. Tirar Dúvidas (texto/imagem) 💬",
                    "2": "2. Leia e Aprenda 📚",
                    "3": "3. Resumo 🧠",
                    "4": "4. Flashcards 🃏",
                    "5": "5. Lista de Exercícios 📝",
                    "6": "6. Finalizar ⏸️",
                    "7": "6. Finalizar ⏸️"
                  };
                  handleSendRef.current(trackLabels[num] || num);
                } else {
                  // Em listas de desambiguação de temas (ex: 1️⃣ Princípio de Pascal, 2️⃣ Triângulo de Pascal),
                  // envia estritamente o número da opção para evitar colisão com o menu de trilhas!
                  handleSendRef.current(num);
                }
              }
            }}
          >
            <span
              style={{
                color: theme === "dark" ? "#ffffff" : "#000000",
                fontWeight: 800,
                lineHeight: 1,
                fontSize: "0.9rem"
              }}
            >
              {num}
            </span>
          </button>
        );
      } else {
        if (i > 0 && part.startsWith(" ")) {
          part = part.slice(1);
        }
        if (part) {
          result.push(part);
        }
      }
    }
    return result;
  };

  const processChildren = (children: any): any => {
    return React.Children.map(children, (child) => {
      if (typeof child === "string") {
        return renderWithBadges(child);
      }
      if (React.isValidElement(child) && (child.props as any)?.children) {
        return React.cloneElement(child, {
          ...(child.props as any),
          children: processChildren((child.props as any).children),
        });
      }
      return child;
    });
  };

  const getNodeText = (node: any): string => {
    if (!node) return "";
    if (typeof node === "string") return node;
    if (typeof node === "number") return String(node);
    if (Array.isArray(node)) return node.map(getNodeText).join("");
    if (React.isValidElement(node) && (node.props as any)?.children) {
      return getNodeText((node.props as any).children);
    }
    return "";
  };

  const stripReactPrefix = (children: any, prefix: string): any => {
    const childArray = Array.isArray(children) ? [...children] : [children];
    if (childArray.length === 0) return children;

    const first = childArray[0];
    if (typeof first === "string") {
      const escaped = prefix.replace(/[-\/\\^$*+?.()|[\]{}]/g, "\\$&");
      const stripped = first.replace(new RegExp("^\\s*" + escaped + "\\s*", "i"), "");
      return [stripped, ...childArray.slice(1)];
    }

    const firstText = (first && first.props && first.props.children ? getNodeText(first.props.children) : "");
    const cleanPrefix = prefix.replace(/:$/, "").trim().toLowerCase();
    if (firstText.trim().toLowerCase().startsWith(cleanPrefix)) {
      const remaining = childArray.slice(1);
      if (remaining.length > 0 && typeof remaining[0] === "string") {
        remaining[0] = remaining[0].replace(/^\s*[:\-–—]?\s*/, "");
      }
      return remaining;
    }
    return children;
  };

  const stripAltPrefix = (children: any): any => {
    const childArray = Array.isArray(children) ? [...children] : [children];
    if (childArray.length === 0) return children;

    const first = childArray[0];
    if (typeof first === "string") {
      const stripped = first.replace(/^[a-eA-E][\)\.][ \t]*/, "");
      return [stripped, ...childArray.slice(1)];
    }
    return children;
  };

  return {
    p: ({ node, children, ...props }: any) => {
      const textStr = getNodeText(children).trim();

      // 0. Se for linha de Menu de Trilhas ou Opção de Desambiguação (com badge laranja), torna a linha inteira interativa com clique direto
      const trilhaRegex = /^[ \t]*[1-6]\uFE0F?\u20E3/;
      if (trilhaRegex.test(textStr)) {
        const numMatch = textStr.match(/^([1-6])/);
        const num = numMatch ? numMatch[1] : null;
        const isTrackMenuLine = /Tirar?\s+D[úu]vidas|Leia\s+e\s+Aprenda|Estudo\s+Dirigido|Aprender|Resumo|Flashcards|Lista\s+de\s+Exerc[íi]cios|Praticar|Finalizar/i.test(textStr);
        return (
          <p
            className="my-2.5 leading-relaxed text-[var(--text-primary)] text-[0.98rem] cursor-pointer group"
            onClick={() => {
              if (!isTypingRef.current && num) {
                if (isTrackMenuLine) {
                  const trackLabels: Record<string, string> = {
                    "1": "1. Tirar Dúvidas (texto/imagem) 💬",
                    "2": "2. Leia e Aprenda 📚",
                    "3": "3. Resumo 🧠",
                    "4": "4. Flashcards 🃏",
                    "5": "5. Lista de Exercícios 📝",
                    "6": "6. Finalizar ⏸️",
                  };
                  handleSendRef.current(trackLabels[num] || num);
                } else {
                  // Em listas de desambiguação de temas (ex: 1️⃣ Eletrostática, 2️⃣ Eletrodinâmica),
                  // envia estritamente o número da opção para nunca colidir com o Menu de Trilhas!
                  handleSendRef.current(num);
                }
              }
            }}
            {...props}
          >
            {processChildren(children)}
          </p>
        );
      }

      // 0.1 Fallback para Título de Tópico se vier encapsulado em parágrafo <p>
      const topicMatch = textStr.match(/^(?:###\s*)?(?:Microciclo|Miniciclo)\s*(?:\d+)?[\s:—–-]+(.*)/i);
      if (topicMatch) {
        const cleanTitle = topicMatch[1].trim();
        return (
          <div className="mt-8 mb-6 p-4 md:p-5 rounded-2xl bg-gradient-to-r from-[var(--accent-primary-light)] via-[var(--bg-elevated)] to-transparent border border-[var(--accent-primary)]/25 border-l-4 border-l-[var(--accent-primary)] shadow-sm w-full">
            <div className="flex items-center gap-2 text-xs font-extrabold uppercase tracking-widest text-[var(--accent-primary)] mb-1.5">
              <span className="w-2 h-2 rounded-full bg-[var(--accent-primary)] animate-pulse inline-block" />
              <span>Tópico de Estudo</span>
            </div>
            <h3 className="text-xl md:text-2xl font-extrabold text-[var(--text-primary)] tracking-tight leading-snug m-0 p-0 border-0 bg-transparent">
              {cleanTitle}
            </h3>
          </div>
        );
      }

      // 0.2 Confirmação de Gabarito em Feedback (evita virar botão falso de quiz)
      const isGabarito =
        textStr.startsWith("✅") ||
        textStr.toLowerCase().startsWith("gabarito:") ||
        (Array.isArray(children) && children.length === 1 && React.isValidElement(children[0]) && (children[0] as any).type === "strong" && /^([a-eA-E])[\)\.]/.test(textStr));

      if (isGabarito) {
        return (
          <div className="my-4 p-4 rounded-xl bg-emerald-500/10 border border-emerald-500/30 text-[var(--text-primary)] shadow-xs flex items-start gap-3">
            <span className="text-xl select-none text-emerald-400">✅</span>
            <div className="flex-1 font-medium text-[0.98rem] leading-relaxed">
              {processChildren(children)}
            </div>
          </div>
        );
      }

      // 1. Alternativas de Múltipla Escolha: a), b), c), d), e)
      const altMatch = textStr.match(/^([a-eA-E])[\)\.][ \t]+/);
      if (altMatch) {
        const letter = altMatch[1].toUpperCase();
        const contentChildren = stripAltPrefix(children);

        return (
          <button
            type="button"
            disabled={isTyping}
            onClick={() => {
              if (!isTypingRef.current) {
                handleSendRef.current(letter.toLowerCase());
              }
            }}
            className="w-full text-left my-2 p-3.5 md:p-4 rounded-xl bg-[var(--bg-card)] border border-[var(--border-subtle)] hover:border-[var(--accent-primary)] hover:bg-[var(--bg-hover)] active:scale-[0.99] transition-all duration-150 shadow-sm flex items-start gap-3.5 group cursor-pointer"
            title={`Escolher alternativa ${letter}`}
          >
            <span className="w-7 h-7 rounded-lg bg-[var(--accent-primary-light)] text-[var(--accent-primary)] font-extrabold flex items-center justify-center shrink-0 text-sm group-hover:bg-[var(--accent-primary)] group-hover:text-black transition-colors shadow-xs">
              {letter}
            </span>
            <span className="flex-1 text-[var(--text-primary)] text-[0.96rem] leading-relaxed pt-0.5 font-normal">
              {processChildren(contentChildren)}
            </span>
          </button>
        );
      }

      // 2. Card Destacado para Objetivo de Aprendizagem
      if (textStr.startsWith("Objetivo:")) {
        const contentChildren = stripReactPrefix(children, "Objetivo:");
        return (
          <div className="my-5 p-4 md:p-4.5 rounded-xl bg-[var(--bg-secondary)] border border-[var(--border-subtle)] border-l-4 border-l-[var(--accent-primary)] shadow-sm">
            <div className="flex items-center gap-2 text-xs font-bold uppercase tracking-wider text-[var(--accent-primary)] mb-1.5">
              <span className="text-sm select-none">🎯</span>
              <span>Objetivo de Aprendizagem</span>
            </div>
            <div className="text-[var(--text-primary)] leading-relaxed text-[0.97rem]">
              {processChildren(contentChildren)}
            </div>
          </div>
        );
      }

      // 3. Card Destacado para Checagem de Compreensão
      if (textStr.startsWith("Checagem:")) {
        const contentChildren = stripReactPrefix(children, "Checagem:");
        return (
          <div className="mt-7 mb-4 p-4.5 md:p-5 rounded-2xl bg-[var(--bg-secondary)] border border-[var(--border-subtle)] border-l-4 border-l-[var(--accent-primary)] shadow-sm">
            <div className="flex items-center gap-2 text-xs font-bold uppercase tracking-wider text-[var(--accent-primary)] mb-2">
              <span className="text-base select-none">✍️</span>
              <span>Checagem de Compreensão</span>
            </div>
            <div className="text-[var(--text-primary)] font-medium leading-relaxed text-[1rem]">
              {processChildren(contentChildren)}
            </div>
          </div>
        );
      }

      // 4. Callout Pedagógico para Destaques Conceituais
      if (
        textStr.startsWith("Pense assim:") ||
        textStr.startsWith("Em outras palavras:") ||
        textStr.startsWith("Importante:") ||
        textStr.startsWith("Atenção:") ||
        textStr.startsWith("Dica:")
      ) {
        let icon = "💡";
        let label = "Destaque Conceitual";
        if (textStr.startsWith("Pense assim:")) {
          icon = "💡";
          label = "Pense assim";
        } else if (textStr.startsWith("Em outras palavras:")) {
          icon = "💡";
          label = "Em outras palavras";
        } else if (textStr.startsWith("Atenção:")) {
          icon = "⚠️";
          label = "Atenção aos Detalhes";
        } else if (textStr.startsWith("Importante:")) {
          icon = "📌";
          label = "Conceito Fundamental";
        } else if (textStr.startsWith("Dica:")) {
          icon = "✨";
          label = "Dica Prática";
        }

        const prefix = textStr.split(":")[0] + ":";
        const contentChildren = stripReactPrefix(children, prefix);

        return (
          <div className="my-4.5 p-4 rounded-xl bg-[var(--bg-secondary)]/90 border border-[var(--border-subtle)] border-l-4 border-l-[var(--accent-primary)] text-[var(--text-secondary)] leading-relaxed text-[0.96rem] shadow-xs">
            <div className="flex items-center gap-2 text-xs font-bold uppercase tracking-wider text-[var(--accent-primary)] mb-1.5">
              <span className="text-sm select-none">{icon}</span>
              <span>{label}</span>
            </div>
            <div>
              {processChildren(contentChildren)}
            </div>
          </div>
        );
      }

      // 5. Nota de Rodapé / Mensagem de Encorajamento
      const lower = textStr.toLowerCase();
      if (
        lower.startsWith("fica tranquilo") ||
        lower.startsWith("qual alternativa") ||
        lower.startsWith("aguardo sua resposta") ||
        lower.startsWith("qual opção") ||
        lower.startsWith("envie sua resposta")
      ) {
        return (
          <div className="mt-4 mb-2 p-3 rounded-xl bg-[var(--bg-card)]/60 border border-[var(--border-subtle)]/70 text-xs md:text-sm text-[var(--text-muted)] italic flex items-center gap-2.5">
            <span className="text-base select-none">💡</span>
            <span className="flex-1">{processChildren(children)}</span>
          </div>
        );
      }

      return (
        <p className="my-3 leading-relaxed text-[var(--text-primary)] text-[0.98rem]" {...props}>
          {processChildren(children)}
        </p>
      );
    },
    ol: ({ node, children, ...props }: any) => (
      <ol className="list-decimal pl-6 my-3 space-y-2 marker:text-[var(--accent-primary)] marker:font-bold" {...props}>
        {processChildren(children)}
      </ol>
    ),
    ul: ({ node, children, ...props }: any) => (
      <ul className="list-disc pl-6 my-3 space-y-2 marker:text-[var(--accent-primary)]" {...props}>
        {processChildren(children)}
      </ul>
    ),
    li: ({ node, children, ...props }: any) => (
      <li className="my-1.5 leading-relaxed" {...props}>
        {processChildren(children)}
      </li>
    ),
    strong: ({ node, children, ...props }: any) => (
      <strong className="font-bold text-[var(--text-primary)]" {...props}>
        {processChildren(children)}
      </strong>
    ),
    blockquote: ({ node, children, ...props }: any) => (
      <blockquote className="my-4 p-4 border-l-4 border-[var(--accent-primary)] bg-[var(--bg-secondary)] rounded-r-xl italic text-[var(--text-secondary)] shadow-sm" {...props}>
        {processChildren(children)}
      </blockquote>
    ),
    table: ({ node, children, ...props }: any) => (
      <div className="w-full my-5 overflow-x-auto rounded-xl border border-[var(--border-medium)] shadow-sm">
        <table className="w-full border-collapse text-left text-sm md:text-base" {...props}>
          {processChildren(children)}
        </table>
      </div>
    ),
    th: ({ node, children, ...props }: any) => (
      <th className="bg-[var(--bg-secondary)] text-[var(--accent-primary)] font-bold px-4 py-3 border-b-2 border-[var(--border-medium)]" {...props}>
        {processChildren(children)}
      </th>
    ),
    td: ({ node, children, ...props }: any) => (
      <td className="px-4 py-2.5 border-b border-[var(--border-subtle)] bg-[var(--bg-card)]" {...props}>
        {processChildren(children)}
      </td>
    ),
    h1: ({ node, children, ...props }: any) => (
      <h1 className="text-2xl md:text-3xl font-extrabold mt-8 mb-4 text-[var(--text-primary)] leading-tight border-b-2 border-[var(--border-medium)] pb-2" {...props}>
        {processChildren(children)}
      </h1>
    ),
    h2: ({ node, children, ...props }: any) => (
      <h2 className="text-xl md:text-2xl font-bold mt-7 mb-3.5 pb-2 border-b border-[var(--border-medium)] text-[var(--text-primary)] leading-snug flex items-center gap-2" {...props}>
        {processChildren(children)}
      </h2>
    ),
    h3: ({ node, children, ...props }: any) => {
      const headingText = getNodeText(children).trim();
      const cleanTitle = headingText.replace(/^(?:microciclo|miniciclo)\s*(?:\d+)?[\s:—–-]+/i, "");

      return (
        <div className="mt-8 mb-6 p-4 md:p-5 rounded-2xl bg-gradient-to-r from-[var(--accent-primary-light)] via-[var(--bg-elevated)] to-transparent border border-[var(--accent-primary)]/25 border-l-4 border-l-[var(--accent-primary)] shadow-sm w-full">
          <div className="flex items-center gap-2 text-xs font-extrabold uppercase tracking-widest text-[var(--accent-primary)] mb-1.5">
            <span className="w-2 h-2 rounded-full bg-[var(--accent-primary)] animate-pulse inline-block" />
            <span>Tópico de Estudo</span>
          </div>
          <h3 className="text-xl md:text-2xl font-extrabold text-[var(--text-primary)] tracking-tight leading-snug m-0 p-0 border-0 bg-transparent" {...props}>
            {cleanTitle || processChildren(children)}
          </h3>
        </div>
      );
    },
    h4: ({ node, children, ...props }: any) => (
      <h4 className="text-base font-semibold mt-4 mb-2 text-[var(--text-primary)]" {...props}>
        {processChildren(children)}
      </h4>
    ),
    hr: () => (
      <hr className="my-7 border-0 h-px bg-gradient-to-r from-transparent via-[var(--border-subtle)] to-transparent" />
    ),
  };
  }, [theme, isTyping]);

  return (

    <div className="flex h-screen w-full bg-[var(--bg-primary)] overflow-hidden font-sans">

      

      {/* Sidebar Overlay (Mobile) */}

      {isSidebarOpen && (

        <div 

          className="fixed inset-0 bg-black/50 z-40 md:hidden"

          onClick={() => setIsSidebarOpen(false)}

        />

      )}



      {/* Sidebar */}

      <aside className={`

        fixed inset-y-0 left-0 z-50 w-72 bg-[var(--bg-secondary)] border-r border-[var(--border-subtle)] flex flex-col p-4

        transform transition-transform duration-300 ease-in-out

        ${isSidebarOpen ? "translate-x-0" : "-translate-x-full"}

        md:relative md:translate-x-0

      `}>

        <div className="flex items-center justify-between mb-8">

          <div className="flex items-center gap-3">

            <div className="w-10 h-10 rounded-[12px] bg-[var(--accent-primary)] flex items-center justify-center shadow-sm">

              <img src={theme === "dark" ? "./owl-white.png" : "./owl-black.png"} alt="Mob.me" className="w-6 h-6 object-contain" />

            </div>

            <span className="font-extrabold text-[22px] tracking-tight text-[var(--text-primary)]">Mob.me</span>

          </div>

          <button className="md:hidden p-2 text-[var(--text-secondary)]" onClick={() => setIsSidebarOpen(false)}>

            <X size={20} />

          </button>

        </div>



        <button 

          onClick={() => {

            startNewSession();

            if (window.innerWidth < 768) setIsSidebarOpen(false);

          }}

          className="flex items-center justify-center gap-1.5 w-full py-2.5 mb-8 bg-transparent border border-[var(--border-medium)] rounded-full text-[var(--text-primary)] font-bold text-[15px] hover:bg-[var(--bg-hover)] transition-colors"

        >

          <span>+</span> Nova Conversa

        </button>



        <div className="text-[13px] font-bold text-[var(--text-muted)] uppercase tracking-wider mb-3">Histórico</div>

        

        <div className="flex-1 overflow-y-auto space-y-1">

          {sessions.map(session => (

            <div 

              key={session.id} 

              className={`flex items-center justify-between p-3 rounded-lg cursor-pointer group ${currentSessionId === session.id ? 'bg-[var(--bg-hover)]' : 'hover:bg-[var(--bg-hover)]'}`}

            >

              {editingSessionId === session.id ? (

                <input 

                  type="text" 

                  value={editTitle}

                  onChange={e => setEditTitle(e.target.value)}

                  onBlur={() => {

                    setSessions(prev => prev.map(s => s.id === session.id ? { ...s, title: editTitle } : s));

                    setEditingSessionId(null);

                    const isLocalhost = window.location.hostname === 'localhost' || window.location.hostname === '127.0.0.1';

                    const API_BASE = isLocalhost ? "http://127.0.0.1:8000" : "https://api.educamob.com.br";

                    fetch(`${API_BASE}/api/sessions/${session.id}/title`, {

                      method: 'PUT',

                      headers: { 'Content-Type': 'application/json' },

                      body: JSON.stringify({ title: editTitle })

                    }).catch(console.error);

                  }}

                  onKeyDown={e => {

                    if (e.key === "Enter") {

                      setSessions(prev => prev.map(s => s.id === session.id ? { ...s, title: editTitle } : s));

                      setEditingSessionId(null);

                      const isLocalhost = window.location.hostname === 'localhost' || window.location.hostname === '127.0.0.1';

                      const API_BASE = isLocalhost ? "http://127.0.0.1:8000" : "https://api.educamob.com.br";

                      fetch(`${API_BASE}/api/sessions/${session.id}/title`, {

                        method: 'PUT',

                        headers: { 'Content-Type': 'application/json' },

                        body: JSON.stringify({ title: editTitle })

                      }).catch(console.error);

                    }

                  }}

                  autoFocus

                  className="w-full bg-[var(--bg-input)] text-[var(--text-primary)] border border-[var(--accent-primary)] rounded px-2 py-1 text-sm outline-none"

                />

              ) : (

                <>

                  <div 

                    className="flex items-center gap-3 text-[var(--text-secondary)] flex-1 overflow-hidden"

                    onClick={() => loadSession(session.id)}

                  >

                    <MessageCircle size={16} className="shrink-0" />

                    <span className="truncate text-sm">{session.title}</span>

                  </div>

                  <button 

                    onClick={(e) => {

                      e.stopPropagation();

                      setEditTitle(session.title);

                      setEditingSessionId(session.id);

                    }}

                    className="text-[var(--text-muted)] opacity-0 group-hover:opacity-100 hover:text-[var(--text-primary)] transition-opacity p-1"

                  >

                    <Edit2 size={14} />

                  </button>

                </>

              )}

            </div>

          ))}

        </div>

        {/* Sidebar Footer: Feedback & User Profile / Logout */}
        <div className="pt-3 mt-auto border-t border-[var(--border-subtle)] space-y-2 shrink-0">
          <button
            onClick={() => {
              setIsFeedbackModalOpen(true);
              if (window.innerWidth < 768) setIsSidebarOpen(false);
            }}
            className="flex items-center gap-2.5 w-full px-3 py-2 text-xs font-semibold rounded-xl text-[var(--text-secondary)] hover:text-[var(--text-primary)] hover:bg-[var(--bg-hover)] transition-colors text-left cursor-pointer"
          >
            <MessageSquarePlus size={16} className="text-[var(--accent-primary)] shrink-0" />
            <span className="truncate">Reportar erro ou sugestão</span>
          </button>

          <div className="flex items-center justify-between px-3 py-2 rounded-xl bg-[var(--bg-card)] border border-[var(--border-subtle)]">
            <div className="flex items-center gap-2.5 min-w-0">
              <div className="w-8 h-8 rounded-full bg-[var(--accent-primary-light)] text-[var(--accent-primary)] flex items-center justify-center shrink-0 font-bold text-xs">
                {currentUser.name ? currentUser.name.charAt(0).toUpperCase() : <User size={14} />}
              </div>
              <div className="min-w-0 flex-1">
                <div className="text-xs font-bold text-[var(--text-primary)] truncate">
                  {currentUser.name || "Estudante"}
                </div>
                <div className="text-[10px] text-[var(--text-muted)] truncate">
                  {currentUser.email || "Aluno Mob.me"}
                </div>
              </div>
            </div>
            <button
              onClick={() => setIsLogoutModalOpen(true)}
              title="Sair da conta"
              className="p-1.5 text-[var(--text-muted)] hover:text-red-400 hover:bg-red-500/10 rounded-lg transition-colors shrink-0 cursor-pointer"
            >
              <LogOut size={16} />
            </button>
          </div>
        </div>

      </aside>



      {/* Main Content */}

      <div className="flex-1 relative min-w-0 w-full min-h-screen">

        

        {/* Header */}

        <header className="fixed top-0 left-0 right-0 h-[68px] md:left-[280px] flex items-center justify-between px-4 py-3 z-30 bg-[var(--bg-primary)]/80 backdrop-blur-md">

          <div className="flex items-center gap-3">

            <button 

              className="md:hidden p-2 -ml-2 text-[var(--text-primary)] bg-[var(--bg-elevated)] border border-[var(--border-medium)] rounded-xl"

              onClick={() => setIsSidebarOpen(true)}

            >

              <Menu size={20} />

            </button>

            <a 

              href="https://educamob.com.br" 

              className="inline-flex items-center px-4 py-2 bg-[var(--bg-elevated)] border border-[var(--border-medium)] rounded-full text-[var(--text-primary)] font-semibold text-sm hover:bg-[var(--bg-hover)] transition-colors no-underline"

            >

              ← Voltar

            </a>

          </div>



          <div className="flex items-center gap-2">

            <button 
              onClick={() => setIsFeedbackModalOpen(true)}
              title="Reportar erro ou enviar sugestão"
              className="flex items-center gap-1.5 px-3 py-1.5 text-xs font-semibold rounded-full bg-[var(--bg-elevated)] border border-[var(--border-medium)] text-[var(--text-secondary)] hover:text-[var(--text-primary)] hover:bg-[var(--bg-hover)] transition-colors cursor-pointer"
            >
              <MessageSquarePlus size={15} className="text-[var(--accent-primary)]" />
              <span className="hidden sm:inline">Feedback</span>
            </button>

            <button 

              onClick={toggleTheme}

              className="flex items-center w-[52px] h-[28px] border-2 border-[var(--text-primary)] rounded-full relative transition-colors cursor-pointer"

              title="Alternar tema"

            >

              {/* Background Icons */}

              <div className="absolute inset-0 flex items-center justify-between px-1.5 w-full pointer-events-none">

                <Sun size={15} className="text-[var(--text-primary)] stroke-[2.5]" />

                <Moon size={13} className="text-[var(--text-primary)] stroke-[2.5] fill-[var(--text-primary)]" />

              </div>

              

              {/* Sliding Thumb */}

              <div 

                className={`w-5 h-5 rounded-full bg-[var(--text-primary)] transform transition-transform duration-300 ease-in-out relative z-10 ${

                  theme === "dark" ? "translate-x-[25px]" : "translate-x-[3px]"

                }`}

              />

            </button>

            <button 
              onClick={() => setIsLogoutModalOpen(true)}
              title="Sair da conta"
              className="p-2 text-[var(--text-secondary)] hover:text-red-400 hover:bg-red-500/10 border border-[var(--border-medium)] rounded-full bg-[var(--bg-elevated)] transition-colors cursor-pointer"
            >
              <LogOut size={16} />
            </button>

          </div>

        </header>

        {/* Notificação Flutuante de Atualização Transparente */}
        {hasNewVersion && (
          <div className="fixed top-20 z-50 left-1/2 -translate-x-1/2 flex items-center gap-2.5 px-4 py-2 rounded-full bg-[var(--accent-primary)] text-white shadow-2xl border border-white/25 animate-bounce">
            <Sparkles size={16} className="text-amber-300" />
            <span className="text-xs font-bold tracking-wide">Nova versão da Mob.me disponível!</span>
            <button
              type="button"
              onClick={() => window.location.reload()}
              className="ml-1 px-3 py-1 text-xs font-extrabold bg-white text-black rounded-full hover:bg-neutral-100 transition-all shadow-sm active:scale-95 cursor-pointer"
            >
              Atualizar agora
            </button>
          </div>
        )}

        {/* Chat Area */}

        <main className="fixed top-[68px] left-0 right-0 md:left-[280px] overflow-y-auto p-4 flex flex-col items-center z-10" style={{ height: 'calc(100vh - 68px)', paddingBottom: '50vh' }}>
          <div className="w-full flex flex-col items-center">
            {messages.length === 0 ? (
              <div className="flex flex-col items-center justify-center flex-1 h-full min-h-[60vh] w-full max-w-3xl">
                <div className="w-24 h-24 mb-6 bg-[var(--accent-primary)] rounded-3xl flex items-center justify-center shadow-lg shadow-[var(--accent-primary-light)] animate-[float_4s_ease-in-out_infinite]">
                  <img src="./owl-white.png" alt="Mob.me" className="w-16 h-16 object-contain" />
                </div>
                <h1 className="text-2xl md:text-3xl font-bold text-[var(--text-primary)] mb-3 text-center">
                  Oi! Aqui é a <span className="text-[var(--accent-primary)]">Mob.me</span>,<br/> o que vamos aprender hoje?
                </h1>
                <p className="text-[var(--text-secondary)] text-center max-w-md mb-10 text-balance text-sm md:text-base">
                  A Educamob em versão I.A. Envie sua dúvida por texto ou foto e lembre-se: escola é onde você aprende!
                </p>
                <div className="flex flex-wrap justify-center gap-3 w-full max-w-2xl">
                  {SUGGESTIONS.map(s => (
                    <button 
                      key={s}
                      onClick={() => handleSend(s)}
                      className="px-5 py-3 bg-[var(--bg-card)] border border-[var(--border-subtle)] rounded-full text-[var(--text-secondary)] text-sm hover:border-[var(--accent-primary)] hover:text-[var(--text-primary)] transition-all flex items-center gap-2"
                    >
                      {s}
                    </button>
                  ))}
                </div>
              </div>
            ) : (
              <div className="w-full flex flex-col items-center space-y-6">
                {messages.map(msg => (
                  <ChatMessageItem
                    key={msg.id}
                    msg={msg}
                    markdownComponents={markdownComponents}
                  />
                ))}

                {isTyping && (
                  <div className="w-full max-w-3xl flex justify-start animate-[fadeIn_0.3s_ease-in-out]">
                    <div className="flex gap-4 flex-row items-center">
                      <div className={`w-10 h-10 rounded-xl shrink-0 bg-[var(--accent-primary)] flex items-center justify-center ${loadingTrack ? "shadow-md animate-pulse" : ""}`}>
                        <img src="./owl-white.png" alt="Mob.me" className="w-6 h-6 object-contain" />
                      </div>
                      {loadingTrack && LOADING_MESSAGES[loadingTrack] ? (
                        <div className="flex items-center gap-3.5 px-5 py-3.5 bg-[var(--bg-elevated)] border border-[var(--border-subtle)] rounded-2xl rounded-tl-sm shadow-sm max-w-[90%] md:max-w-[80%] min-h-[52px] transition-all duration-300">
                          <div className="flex gap-1.5 shrink-0">
                            <div className="w-2 h-2 rounded-full bg-[var(--accent-primary)] animate-bounce" style={{ animationDelay: "0ms" }} />
                            <div className="w-2 h-2 rounded-full bg-[var(--accent-primary)] animate-bounce" style={{ animationDelay: "150ms" }} />
                            <div className="w-2 h-2 rounded-full bg-[var(--accent-primary)] animate-bounce" style={{ animationDelay: "300ms" }} />
                          </div>
                          <span 
                            key={loadingMessageIndex} 
                            className="text-sm font-medium text-[var(--text-secondary)] animate-[fadeIn_0.3s_ease-in-out]"
                          >
                            {LOADING_MESSAGES[loadingTrack][loadingMessageIndex % LOADING_MESSAGES[loadingTrack].length]}
                          </span>
                        </div>
                      ) : (
                        <div className="flex items-center px-4 bg-[var(--bg-elevated)] border border-[var(--border-subtle)] rounded-2xl rounded-tl-sm h-12">
                          <div className="flex gap-1.5">
                            <div className="w-2 h-2 rounded-full bg-[var(--text-muted)] animate-bounce" style={{ animationDelay: "0ms" }} />
                            <div className="w-2 h-2 rounded-full bg-[var(--text-muted)] animate-bounce" style={{ animationDelay: "150ms" }} />
                            <div className="w-2 h-2 rounded-full bg-[var(--text-muted)] animate-bounce" style={{ animationDelay: "300ms" }} />
                          </div>
                        </div>
                      )}
                    </div>
                  </div>
                )}
                <div ref={messagesEndRef} />
              </div>
            )}
          </div>
        </main>



        {/* Input Area Desacoplado (120 FPS / Zero Lag de Digitação) */}
        <ChatInputArea
          isTyping={isTyping}
          onSend={handleSend}
          keyboardHeight={keyboardHeight}
        />

      </div>

      {/* Modal de Confirmação de Logout */}
      {isLogoutModalOpen && (
        <div className="fixed inset-0 z-50 flex items-center justify-center p-4 bg-black/60 backdrop-blur-sm animate-in fade-in duration-200">
          <div className="bg-[var(--bg-card)] border border-[var(--border-medium)] rounded-2xl p-6 max-w-sm w-full shadow-2xl space-y-4">
            <div className="flex items-center gap-3">
              <div className="w-10 h-10 rounded-full bg-red-500/10 text-red-500 flex items-center justify-center shrink-0">
                <LogOut size={20} />
              </div>
              <div>
                <h3 className="font-bold text-base text-[var(--text-primary)]">Sair da conta</h3>
                <p className="text-xs text-[var(--text-secondary)] mt-0.5">Deseja realmente encerrar sua sessão na Mob.me?</p>
              </div>
            </div>
            <div className="flex items-center justify-end gap-2 pt-2">
              <button
                type="button"
                onClick={() => setIsLogoutModalOpen(false)}
                className="px-4 py-2 rounded-xl text-xs font-semibold text-[var(--text-secondary)] hover:bg-[var(--bg-hover)] transition-colors cursor-pointer"
              >
                Cancelar
              </button>
              <button
                type="button"
                onClick={handleLogout}
                className="px-4 py-2 rounded-xl text-xs font-semibold bg-red-600 hover:bg-red-700 text-white transition-colors shadow-sm cursor-pointer"
              >
                Sim, sair
              </button>
            </div>
          </div>
        </div>
      )}

      {/* Modal de Reportar Erro ou Enviar Sugestão */}
      {isFeedbackModalOpen && (
        <div className="fixed inset-0 z-50 flex items-center justify-center p-4 bg-black/60 backdrop-blur-sm animate-in fade-in duration-200 overflow-y-auto">
          <div className="bg-[var(--bg-card)] border border-[var(--border-medium)] rounded-2xl p-6 max-w-lg w-full shadow-2xl space-y-4 my-8">
            {feedbackSentSuccess ? (
              <div className="py-8 flex flex-col items-center justify-center text-center space-y-3 animate-in zoom-in-95 duration-200">
                <div className="w-14 h-14 rounded-full bg-green-500/10 text-green-500 flex items-center justify-center mb-1">
                  <Check size={32} />
                </div>
                <h3 className="text-lg font-bold text-[var(--text-primary)]">
                  Relato enviado com sucesso!
                </h3>
                <p className="text-xs text-[var(--text-secondary)] max-w-sm">
                  Muito obrigado pela sua colaboração! Nossa equipe pedagógica e de tecnologia analisa cada mensagem para deixar a Mob.me cada dia melhor.
                </p>
                <button
                  type="button"
                  onClick={() => {
                    setIsFeedbackModalOpen(false);
                    setFeedbackSentSuccess(false);
                    setFeedbackDescription("");
                  }}
                  className="mt-2 px-5 py-2 bg-[var(--accent-primary)] hover:bg-[var(--accent-primary-dark)] text-white text-xs font-bold rounded-xl transition-colors cursor-pointer shadow-sm"
                >
                  Fechar
                </button>
              </div>
            ) : (
              <>
                {/* Header do Modal */}
                <div className="flex items-center justify-between pb-3 border-b border-[var(--border-subtle)]">
                  <div className="flex items-center gap-2.5">
                    <div className="w-8 h-8 rounded-xl bg-[var(--accent-primary)] flex items-center justify-center text-white shadow-sm shrink-0">
                      <MessageSquarePlus size={18} />
                    </div>
                    <div>
                      <h3 className="font-bold text-base text-[var(--text-primary)]">
                        Ajude a Mob.me a evoluir
                      </h3>
                      <p className="text-[11px] text-[var(--text-secondary)]">
                        Relate um problema ou envie sua ideia de melhoria
                      </p>
                    </div>
                  </div>
                  <button
                    type="button"
                    onClick={() => {
                      setIsFeedbackModalOpen(false);
                      setFeedbackError(null);
                    }}
                    className="p-1.5 text-[var(--text-muted)] hover:text-[var(--text-primary)] hover:bg-[var(--bg-hover)] rounded-lg transition-colors cursor-pointer"
                  >
                    <X size={18} />
                  </button>
                </div>

                {/* Abas: Reportar Erro vs Sugestão */}
                <div className="grid grid-cols-2 gap-2 p-1 bg-[var(--bg-secondary)] border border-[var(--border-subtle)] rounded-xl">
                  <button
                    type="button"
                    onClick={() => {
                      setFeedbackType("bug");
                      setFeedbackCategory(BUG_CATEGORIES[0]);
                      setFeedbackError(null);
                    }}
                    className={`flex items-center justify-center gap-2 py-2 px-3 rounded-lg text-xs font-bold transition-all cursor-pointer ${
                      feedbackType === "bug"
                        ? "bg-[var(--bg-card)] text-red-400 shadow-sm border border-[var(--border-medium)]"
                        : "text-[var(--text-secondary)] hover:text-[var(--text-primary)]"
                    }`}
                  >
                    <Bug size={14} />
                    Reportar Erro
                  </button>
                  <button
                    type="button"
                    onClick={() => {
                      setFeedbackType("suggestion");
                      setFeedbackCategory(SUGGESTION_CATEGORIES[0]);
                      setFeedbackError(null);
                    }}
                    className={`flex items-center justify-center gap-2 py-2 px-3 rounded-lg text-xs font-bold transition-all cursor-pointer ${
                      feedbackType === "suggestion"
                        ? "bg-[var(--bg-card)] text-[var(--accent-primary)] shadow-sm border border-[var(--border-medium)]"
                        : "text-[var(--text-secondary)] hover:text-[var(--text-primary)]"
                    }`}
                  >
                    <Lightbulb size={14} />
                    Enviar Sugestão
                  </button>
                </div>

                {/* Seletor de Categoria */}
                <div className="space-y-1.5">
                  <label className="text-xs font-bold text-[var(--text-primary)]">
                    Categoria do relato
                  </label>
                  <select
                    value={feedbackCategory}
                    onChange={(e) => setFeedbackCategory(e.target.value)}
                    className="w-full bg-[var(--bg-input)] text-[var(--text-primary)] border border-[var(--border-medium)] rounded-xl px-3 py-2 text-xs outline-none focus:border-[var(--accent-primary)] transition-colors cursor-pointer"
                  >
                    {(feedbackType === "bug" ? BUG_CATEGORIES : SUGGESTION_CATEGORIES).map((cat) => (
                      <option key={cat} value={cat} className="bg-[var(--bg-card)] text-[var(--text-primary)]">
                        {cat}
                      </option>
                    ))}
                  </select>
                </div>

                {/* Textarea */}
                <div className="space-y-1.5">
                  <label className="text-xs font-bold text-[var(--text-primary)]">
                    {feedbackType === "bug" ? "O que aconteceu? (descreva o erro)" : "Qual é a sua sugestão ou ideia?"}
                  </label>
                  <textarea
                    rows={4}
                    value={feedbackDescription}
                    onChange={(e) => {
                      setFeedbackDescription(e.target.value);
                      if (feedbackError) setFeedbackError(null);
                    }}
                    placeholder={
                      feedbackType === "bug"
                        ? "Ex: A Mob.me errou o cálculo da raiz quadrada, a fórmula não renderizou, ou o botão de imagem travou..."
                        : "Ex: Gostaria de poder praticar mais simulados de Biologia, ou receber lembretes de revisão..."
                    }
                    className="w-full bg-[var(--bg-input)] text-[var(--text-primary)] border border-[var(--border-medium)] rounded-xl p-3 text-xs outline-none focus:border-[var(--accent-primary)] transition-colors resize-none placeholder:text-[var(--text-muted)]"
                  />
                </div>

                {/* Opção de Contexto */}
                <label className="flex items-start gap-2.5 cursor-pointer text-xs text-[var(--text-secondary)] select-none">
                  <input
                    type="checkbox"
                    checked={includeContext}
                    onChange={(e) => setIncludeContext(e.target.checked)}
                    className="mt-0.5 accent-[var(--accent-primary)] rounded cursor-pointer"
                  />
                  <span>
                    Incluir dados da conversa atual (ajuda a equipe a diagnosticar e corrigir o problema mais rápido)
                  </span>
                </label>

                {/* Identificação do Usuário */}
                <div className="flex items-center justify-between text-[11px] px-3 py-2 rounded-lg bg-[var(--bg-secondary)] border border-[var(--border-subtle)] text-[var(--text-muted)]">
                  <span>Enviando como: <strong className="text-[var(--text-primary)]">{currentUser.name || "Estudante"}</strong></span>
                  <span className="truncate max-w-[180px]">{currentUser.email || "Aluno Mob.me"}</span>
                </div>

                {/* Mensagem de Erro (Validação) */}
                {feedbackError && (
                  <div className="flex items-center gap-2 text-xs text-red-400 bg-red-500/10 border border-red-500/20 rounded-xl p-2.5">
                    <AlertTriangle size={14} className="shrink-0" />
                    <span>{feedbackError}</span>
                  </div>
                )}

                {/* Botões de Ação */}
                <div className="flex items-center justify-end gap-2 pt-2 border-t border-[var(--border-subtle)]">
                  <button
                    type="button"
                    onClick={() => {
                      setIsFeedbackModalOpen(false);
                      setFeedbackError(null);
                    }}
                    className="px-4 py-2 rounded-xl text-xs font-semibold text-[var(--text-secondary)] hover:bg-[var(--bg-hover)] transition-colors cursor-pointer"
                  >
                    Cancelar
                  </button>
                  <button
                    type="button"
                    disabled={isSendingFeedback}
                    onClick={handleSendFeedback}
                    className="flex items-center gap-1.5 px-4 py-2 rounded-xl text-xs font-bold bg-[var(--accent-primary)] hover:bg-[var(--accent-primary-dark)] text-white transition-colors cursor-pointer shadow-sm disabled:opacity-50 disabled:cursor-not-allowed"
                  >
                    {isSendingFeedback ? (
                      <>
                        <Loader2 size={14} className="animate-spin" />
                        <span>Enviando...</span>
                      </>
                    ) : (
                      <>
                        <Send size={14} />
                        <span>Enviar relato</span>
                      </>
                    )}
                  </button>
                </div>
              </>
            )}
          </div>
        </div>
      )}

    </div>

  );

}

