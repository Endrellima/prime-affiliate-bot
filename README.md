# Léo — Assistente de Ofertas

Horário programado: segunda a sexta, das 09:00 às 18:00 (horário de Brasília).

Esta é a estrutura inicial do bot. Atualmente executa um teste agendado no GitHub Actions e registra a hora. Ainda não busca produtos, gera links de afiliado ou publica conteúdo; essas funções dependem de integrações oficiais/autorizadas.

## Instalação
1. Envie o conteúdo deste ZIP para a raiz do repositório GitHub.
2. Na aba **Ações**, habilite os fluxos de trabalho.
3. Abra `Leo - Horario Comercial` e use **Executar fluxo de trabalho** para testar.

O GitHub Actions usa UTC. O cron configurado corresponde a 09:00–18:00 de Brasília (UTC-3), de segunda a sexta. Execuções agendadas podem atrasar.
