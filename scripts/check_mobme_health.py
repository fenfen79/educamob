import paramiko
import os
import sys

# Corrige o encoding do terminal no Windows para suportar emojis
if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')

# ==========================================
# CONFIGURAÇÕES DE ACESSO - ORACLE CLOUD
# ==========================================
# Edite as variáveis abaixo ou defina via terminal (export ORACLE_SSH_HOST=...)
SSH_HOST = os.environ.get("ORACLE_SSH_HOST", "137.131.163.113")
SSH_USER = os.environ.get("ORACLE_SSH_USER", "ubuntu") # Na Oracle ARM geralmente é 'ubuntu' ou 'opc'
SSH_KEY_PATH = os.environ.get("ORACLE_SSH_KEY", r"C:\Users\nepov\Downloads\ssh-key-2026-06-25.key")

def check_health():
    if SSH_HOST == "SEU_IP_AQUI":
        print("⚠️ ERRO: Por favor, abra o script e configure o IP do seu servidor Oracle (SSH_HOST).")
        sys.exit(1)

    print(f"🔄 Iniciando diagnóstico remoto em {SSH_HOST}...")
    
    # Prepara o cliente SSH
    client = paramiko.SSHClient()
    client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
    
    try:
        # Tenta conectar via chave SSH
        client.connect(hostname=SSH_HOST, username=SSH_USER, key_filename=SSH_KEY_PATH)
        print("✅ Conexão SSH estabelecida com sucesso!\n")
        
        # 1. Verificar Status do Container (mobme-api)
        print("📊 [1/2] Verificando status do container mobme-api...")
        stdin, stdout, stderr = client.exec_command('docker ps --filter "name=mobme-api" --format "Status: {{.Status}}"')
        status = stdout.read().decode('utf-8').strip()
        
        if status:
            print(f"   🟢 {status}")
        else:
            print("   🔴 Container 'mobme-api' NÃO ENCONTRADO ou PARADO!")
            
        # 1.5 Verificar Status do Container (evolution-api)
        print("📊 Verificando status do container evolution-api...")
        stdin, stdout, stderr = client.exec_command('docker ps --filter "name=evolution-api" --format "Status: {{.Status}}"')
        status_evo = stdout.read().decode('utf-8').strip()
        if status_evo:
            print(f"   🟢 {status_evo}")
        else:
            print("   🔴 Container 'evolution-api' NÃO ENCONTRADO ou PARADO!")
        
        # 2. Buscar Erros nas últimas 24h
        print("\n🔎 [2/2] Analisando logs das últimas 24 horas (mobme-api)...")
        # Pega as últimas 24h e filtra por palavras-chave críticas. Adiciona contexto (-B 1 -A 2).
        # Uso de \\b503\\b garante que pegue apenas o código 503 isolado (evitando falsos positivos com portas de rede)
        cmd = 'docker logs --since 24h mobme-api 2>&1 | grep -iE -B 1 -A 2 "error|exception|traceback|\\b503\\b|rate limit"'
        stdin, stdout, stderr = client.exec_command(cmd)
        
        logs = stdout.read().decode('utf-8').strip()
        erros_comando = stderr.read().decode('utf-8').strip()
        
        if logs:
            print("\n⚠️ ATENÇÃO! Foram encontrados os seguintes registros de erro/aviso:")
            print("-" * 65)
            print(logs)
            print("-" * 65)
            print("👉 Dica: Verifique se houve instabilidade na API do Gemini (Erro 503) ou Supabase.")
        else:
            print("\n✅ Saúde 100%! Nenhum erro crítico (error, exception, 503) encontrado nas últimas 24h.")
            
        if erros_comando:
            # Caso o próprio grep dê algum erro diferente
            pass 
            
    except paramiko.ssh_exception.AuthenticationException:
        print("❌ Falha de Autenticação: Verifique se o caminho da chave SSH está correto e se ela tem permissão de acesso.")
    except Exception as e:
        print(f"❌ Falha inesperada: {str(e)}")
    finally:
        client.close()
        print("\n🔌 Conexão encerrada.")

if __name__ == "__main__":
    check_health()
