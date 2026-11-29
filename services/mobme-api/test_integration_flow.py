import asyncio
import os
import sys

sys.path.insert(0, os.path.abspath(os.path.dirname(__file__)))
import main

async def test_all():
    print("=================================================================")
    print("🧪 INICIANDO TESTE DE INTEGRAÇÃO DO FLUXO COMPLETO (E2E SIMULADO)")
    print("=================================================================")

    # 1. Teste de Início de Sessão: 'função do 1 grau' (Caso Luiza)
    s_id = "test-session-e2e-1"
    db_hist = []
    mode, topic, state = await main.resolve_active_mode_and_topic(s_id, db_hist, "função do 1 grau")
    print(f"\n1. Início de Sessão com 'função do 1 grau':")
    print(f"   Modo: {mode} | Tema: {topic} | Disciplina: {state.get('discipline')}")
    assert mode == "modo_menu"
    assert "1" in topic or "afim" in topic.lower()
    assert "quadratica" not in topic.lower() and "2" not in topic
    print("   ✅ Resolução de Início de Sessão APROVADA!")

    # 2. Aluno pede 'menu'
    db_hist.append({"role": "user", "content": "função do 1 grau"})
    db_hist.append({"role": "ai", "content": f"Tema definido: **{topic}**. Como você prefere começar?\n\n1. Tirar Dúvidas..."})
    mode, topic, state = await main.resolve_active_mode_and_topic(s_id, db_hist, "menu")
    print(f"\n2. Comando 'menu':")
    print(f"   Modo: {mode} | Tema: {topic}")
    assert mode == "modo_menu"
    print("   ✅ Retorno ao menu APROVADO!")

    # 3. Aluno tenta mudar de assunto para 'função do 2 grau' dentro do menu
    db_hist.append({"role": "user", "content": "menu"})
    db_hist.append({"role": "ai", "content": f"Tema definido: **{topic}**. Como você prefere começar?\n\n1. Tirar Dúvidas..."})
    mode, topic, state = await main.resolve_active_mode_and_topic(s_id, db_hist, "função do 2 grau")
    print(f"\n3. Tentativa de Novo Assunto no Menu ('função do 2 grau'):")
    print(f"   Modo: {mode} | Tema Mantido: {topic}")
    assert mode == "modo_novo_assunto"
    assert "1" in topic or "afim" in topic.lower()
    print("   ✅ Quebra de Loop em Menu APROVADA (Roteamento estrito para modo_novo_assunto)!")

    # 4. Aluno insiste no novo assunto enquanto em modo_novo_assunto
    db_hist.append({"role": "user", "content": "função do 2 grau"})
    db_hist.append({"role": "ai", "content": "Esta conversa é dedicada a Função do 1º Grau. Para estudar outro tema, clique em + Nova Conversa..."})
    mode, topic, state = await main.resolve_active_mode_and_topic(s_id, db_hist, "mas eu quero estudar funcao do 2 grau")
    print(f"\n4. Aluno insiste em mudar de tema:")
    print(f"   Modo: {mode} | Tema Mantido: {topic}")
    assert mode == "modo_novo_assunto"
    print("   ✅ Blindagem de Sessão Monotemática APROVADA (Insistência contida em modo_novo_assunto)!")

    # 5. Aluno decide continuar no tema atual
    mode, topic, state = await main.resolve_active_mode_and_topic(s_id, db_hist, "vamos continuar aqui entao")
    print(f"\n5. Aluno aceita continuar no tema atual:")
    print(f"   Modo: {mode} | Tema: {topic}")
    assert mode == "modo_menu"
    print("   ✅ Retorno ao estudo do tema aprovado!")

    # 6. Teste de Desambiguação Curricular Dinâmica para 'funções'
    s_id_2 = "test-session-e2e-2"
    mode2, topic2, state2 = await main.resolve_active_mode_and_topic(s_id_2, [], "funções")
    print(f"\n6. Início de Sessão com termo amplo 'funções':")
    print(f"   Modo: {mode2} | Desambiguação Pendente: {state2.get('pending_disambiguation')} | Opções: {len(state2.get('disambiguation_options') or [])}")
    assert mode2 == "modo_acolhida"
    assert state2.get("pending_disambiguation") is not None
    assert len(state2.get("disambiguation_options", [])) >= 2
    print("   ✅ Desambiguação Curricular Dinâmica APROVADA!")

    # 7. Resolução de Arquivo de Exercícios pelo Catálogo (<1ms)
    print("\n7. Resolução de Arquivos de Exercícios:")
    p1, r1 = await main.resolve_exercise_file_for_topic("Função afim ou do 1º grau")
    print(f"   'Função afim ou do 1º grau' -> {r1}")
    assert r1 and "funcao-afim" in r1

    p2, r2 = await main.resolve_exercise_file_for_topic("Função quadrática ou do 2º grau")
    print(f"   'Função quadrática ou do 2º grau' -> {r2}")
    assert r2 and "funcao-quadratica" in r2

    p3, r3 = await main.resolve_exercise_file_for_topic("Segunda Lei de Newton: Princípio Fundamental da Dinâmica")
    print(f"   'Segunda Lei de Newton' -> {r3}")
    assert r3 and ("newton" in r3 or "dinamica" in r3)
    print("   ✅ Resolução de Exercícios via Catálogo APROVADA!")

    print("\n=================================================================")
    print("🎉 TODOS OS 7 TESTES DE INTEGRAÇÃO PASSARAM COM SUCESSO ABSOLUTO!")
    print("=================================================================")

if __name__ == "__main__":
    asyncio.run(test_all())
