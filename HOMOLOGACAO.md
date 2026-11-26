# Homologação v2.1 — 24/11/2026
Autorização do solicitante: executar adequações e publicar depois. Não confundir com autorização da direção para uso de ativos, alteração de domínio, tratamento de dados ou contas externas. Release oficial condicionado aos requisitos P0.

## Concluído no código
- Conferência de informações públicas do coletivo, personal, duração, locação sob consulta, objetivos e circuitos. Distinção formatos/objetivos.
- Centrix: expiração do snapshot no build e navegador, estado vazio sem afirmar ausência de eventos. Link prioritário.
- Loja: link legado no rodapé, inventário inicial de migração.
- Formulário: validação de nome/e-mail, prevenção de envio duplicado enquanto ocupado, tratamento de JSON inválido, confirmação de ID de aceite pelo provedor, alternativa sem JavaScript.
- Gate de release para aprovações, ativos, política e integrações. Nenhum segredo versionado.

## Dependências da escola
1. Entregar ativos autorizados e validar catálogo, identidade e política de privacidade.
2. Definir domínio e estratégia de loja, autorizar gestão DNS e Search Console/Bing.
3. Provisionar e liberar serviços de e-mail/antispam/Redis/GA4; configurar segredos diretamente no ambiente, sem chat. Testar recebimento real.
4. Fornecer API/feed Centrix, caso deseje sincronização; link direto não é sincronização automática.
5. Homologar HTTP, WCAG AA, Lighthouse, analytics, links externos, segurança, e-mail e indexação. O ambiente local não permite acesso de rede para essa validação.

## Execução
`npm run build`, `npm test`, `python3 tests/browser_local.py`, `npm run release:check`. O gate deve bloquear enquanto faltarem requisitos. `RELEASE_APPROVED=yes` não substitui aprovações ou testes reais. Nenhum deploy executado nesta revisão.
