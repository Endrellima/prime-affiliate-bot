from datetime import datetime
from zoneinfo import ZoneInfo

BOT_NAME = "Léo — Assistente de Ofertas"
BRASILIA = ZoneInfo("America/Sao_Paulo")

def main():
    now = datetime.now(BRASILIA)
    print(f"[{now:%Y-%m-%d %H:%M:%S %Z}] {BOT_NAME} iniciou.")
    print("Execução inicial de teste; nenhuma conta acessada e nenhuma publicação feita.")
    # Próximas etapas, somente por integrações oficiais/autorizadas:
    # 1. obter produtos de uma fonte permitida
    # 2. validar links pelo fluxo oficial de afiliados
    # 3. criar conteúdo
    # 4. publicar por API/ferramenta autorizada
    # 5. registrar métricas

if __name__ == "__main__":
    main()
