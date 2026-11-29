import sys
import os

sys.path.insert(0, os.path.abspath(os.path.dirname(__file__)))
from curriculum_matcher import curriculum_matcher

def run_tests():
    print("Iniciando bateria de testes do CurriculumMatcher...")
    
    # Teste 1: Caso Luiza (função do 1 grau)
    r1 = curriculum_matcher.match("função do 1 grau")
    print("\n--- Teste 1: 'função do 1 grau' ---")
    print(f"Match: {r1.is_match} | Broad: {r1.is_broad} | Topic: {r1.canonical_topic} | Disc: {r1.discipline}")
    assert r1.is_match and not r1.is_broad
    assert "1" in r1.canonical_topic or "afim" in r1.canonical_topic.lower()
    assert "quadratica" not in r1.canonical_topic.lower() and "2" not in r1.canonical_topic
    print("✅ Teste 1 APROVADO!")

    # Teste 2: Função do 2º grau
    r2 = curriculum_matcher.match("função do 2 grau")
    print("\n--- Teste 2: 'função do 2 grau' ---")
    print(f"Match: {r2.is_match} | Broad: {r2.is_broad} | Topic: {r2.canonical_topic} | Disc: {r2.discipline}")
    assert r2.is_match and not r2.is_broad
    assert "2" in r2.canonical_topic or "quadratica" in r2.canonical_topic.lower()
    print("✅ Teste 2 APROVADO!")

    # Teste 3: Segunda Lei de Newton
    r3 = curriculum_matcher.match("segunda lei de newton")
    print("\n--- Teste 3: 'segunda lei de newton' ---")
    print(f"Match: {r3.is_match} | Broad: {r3.is_broad} | Topic: {r3.canonical_topic} | Disc: {r3.discipline}")
    assert r3.is_match and not r3.is_broad
    assert "Segunda" in r3.canonical_topic or "2" in r3.canonical_topic
    print("✅ Teste 3 APROVADO!")

    # Teste 4: Desambiguação Orgânica para termo amplo "funções"
    r4 = curriculum_matcher.match("funções")
    print("\n--- Teste 4: 'funções' ---")
    print(f"Match: {r4.is_match} | Broad: {r4.is_broad} | Options count: {len(r4.options or [])}")
    for opt in (r4.options or []):
        print(f"  - {opt}")
    assert r4.is_match and r4.is_broad
    assert len(r4.options) >= 2
    print("✅ Teste 4 APROVADO!")

    # Teste 5: is_different_topic (Luiza estando em 2º grau e digitando 'função do 1 grau')
    current_topic = "Função quadrática ou do 2º grau"
    is_diff = curriculum_matcher.is_different_topic(current_topic, "função do 1 grau", current_discipline="Matemática")
    print(f"\n--- Teste 5: is_different_topic ('{current_topic}' vs 'função do 1 grau') ---")
    print(f"É assunto diferente? {is_diff}")
    assert is_diff is True
    print("✅ Teste 5 APROVADO!")

    # Teste 6: is_different_topic quando a mensagem é dúvida do tema atual
    is_same = curriculum_matcher.is_different_topic(current_topic, "como acho o vertice da parabola?", current_discipline="Matemática")
    print(f"\n--- Teste 6: is_different_topic ('{current_topic}' vs 'como acho o vertice da parabola?') ---")
    print(f"É assunto diferente? {is_same}")
    assert is_same is False
    print("✅ Teste 6 APROVADO!")

    # Teste 7: is_different_topic para comandos de controle / menu
    assert curriculum_matcher.is_different_topic(current_topic, "menu", current_discipline="Matemática") is False
    assert curriculum_matcher.is_different_topic(current_topic, "1", current_discipline="Matemática") is False
    assert curriculum_matcher.is_different_topic(current_topic, "5. Lista de Exercícios", current_discipline="Matemática") is False
    print("✅ Teste 7 APROVADO!")

    print("\n========================================================")
    print("🎉 TODOS OS TESTES DO CURRICULUM MATCHER FORAM APROVADOS!")
    print("========================================================")

if __name__ == "__main__":
    run_tests()
