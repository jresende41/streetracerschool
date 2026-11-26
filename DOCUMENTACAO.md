# Street Racer School · v2.1 — candidato de lançamento
**PUBLICAÇÃO OFICIAL CONDICIONADA À HOMOLOGAÇÃO.** Pacote local independente da v1.0 que está na Vercel. Não altera o projeto remoto, domínio, DNS, Centrix ou Instagram.

## Visualizar localmente
Requer Python 3 e Node 22+. Na pasta raiz: `npm run build`, `npm run dev`, abrir `http://localhost:8080/`. O servidor Python é somente para prévia estática; o formulário em modo local usa mailto. `public/` contém as páginas geradas. Os testes estáticos requerem BeautifulSoup (`pip install beautifulsoup4`); os testes visuais requerem Playwright e Chromium. `npm test` executa testes de API simulada e HTML; `python3 tests/browser_local.py` renderiza HTML local em desktop e mobile. Nenhum teste envia e-mail real.

## Arquitetura
HTML pré-renderizado, CSS e JavaScript nativos, zero dependências JS de produção; 26 páginas, 6 modalidades, 3 circuitos, 6 guias, FAQ, equipe, contato e área do aluno. Centrix é a única referência de eventos e inscrição, com link direto no menu, hero, cards e barra mobile. Não há API pública Centrix confirmada. Os dois cards são referência consultada em 24/11/2026, não disponibilidade ao vivo. Em qualquer ambiente, omitir referências com mais de 24h ou eventos passados; na produção, exigir confirmação da escola. A escola pode atualizar o snapshot com `python3 scripts/update_calendar.py arquivo.json --confirmed-by-school` e regenerar o build, sem deploy automático. Para atualizações sem deploy, negociar feed/API oficial com Centrix. Não raspar nem usar endpoints privados.

## Identidade e conteúdo
Paleta e marca tipográfica provisórias; o Instagram impediu acesso ao feed. As URLs públicas das fotos e logo de referência estão em `data/site.json`. Obter autorização de uso, arquivos originais e manual de marca; otimizar imagens reais localmente para AVIF/WebP, salvar em `assets/`, preencher caminhos `/assets/...` e validar visualmente. Sem permissão, não publicar fotos. Revisar as modalidades (esportiva, defensiva e iniciantes podem ser objetivos do coletivo, não cursos autônomos), artigos, biografias, telefone, e-mail e histórico com a direção. Não inventar depoimentos, avaliações, certificados ou preços.

## Formulário
`api/contact.js` é uma função Vercel: validação servidor, honeypot, tamanho máximo, verificação de origem, Turnstile (hostname/action), rate limit durável por e-mail com Upstash Redis (chave HMAC, TTL 1h), envio textual via Resend. Segredos apenas no ambiente Vercel, conforme `.env.example`; domínio remetente verificado por SPF/DKIM/DMARC, caixa de destino aprovada. Não armazena leads em banco próprio: caixa institucional é o registro inicial; combinar SLA, retenção e acesso. A resposta de sucesso significa aceitação pelo provedor, não entrega confirmada. Testar envio, recebimento, reply-to, antispam e erro de terceiros antes de liberar. Implementação não provisionada nem conectada aos provedores. Não habilitar Turnstile até obter chave pública e segredos. Para maior volume, adicionar proteção global/IP no WAF e CRM com consentimento.

## SEO, analytics e release
- Em desenvolvimento, robots bloqueia crawl e todas as páginas têm noindex. Canonical/sitemap apontam para domínio pretendido, não para domínio Vercel.
- SEO: títulos únicos, descriptions, canonical, Open Graph, sitemap, dados Organization/WebSite/Service/Article/BreadcrumbList. Nenhum Event ou avaliação falsa. Não confundir schema com garantia de rich results.
- GA4: preencher ID no config; só carrega após escolha positiva; eventos `calendar_click`, `whatsapp_click`, `email_click`, `instagram_click`, `contact_mailto`, `generate_lead`. Não enviar PII. Validar consentimento e relatório em tempo real. `calendar_click` é intenção de inscrição, não matrícula. Para medir matrícula concluída, parceria Centrix/relatório de atribuição, sem duplicação de conversões. Revisar aviso e retenção.
- Google Search Console / Bing Webmaster: validar domínio e meta/DNS, sitemap, inspeção URL; IndexNow: chave e arquivo público opcionais, submissão somente após site publicado. Sitemap do site oficial antigo deve ser inventariado; URLs conhecidas têm mapeamento inicial. Manter loja Wix e área de aluno acessíveis; não substituir domínio antes de decidir migração integral ou preservar rotas legadas. Redirecionamentos para conteúdo equivalente, não tudo para home. Evitar canibalização, páginas locais sem valor e metadados duplicados.
- Configuração inicial: `data/site.json` e `data/events.json`. Release exige `RELEASE_APPROVED=yes`, confirmação de conteúdo, ativos, migração, controlador/contato de privacidade e Turnstile. `python3 scripts/build.py` padrão sempre gera noindex. Para release, o operador autorizado deve gerar `vercel.json` **antes** do upload da fonte e configurar `RELEASE_APPROVED=yes` também no ambiente de build, pois a plataforma lê config de rotas antes do build. Não executar enquanto houver bloqueadores de lançamento. Verificar robots, headers e canonical no domínio correto antes da indexação. Fazer auditoria de Lighthouse, WCAG AA, links externos, CSP, 404, analytics, e-mail, perf e segurança real. Registrar resultado e rollback para versão anterior.

## Referências consultadas
- https://streetracer.centrix.app.br/
- https://www.streetracer.com.br/cursospreseciais
- https://www.streetracer.com.br/equipestreetracer
- https://www.streetracer.com.br/c%C3%B3pia-cursos-presenciais
- https://www.instagram.com/streetracerschool/
- https://motoxtreme.com.br/noticia/396 e https://www.motoxtreme.com.br/noticia/410
- https://developers.google.com/search/docs/fundamentals/seo-starter-guide
- https://developers.google.com/search/docs/crawling-indexing/site-move-with-url-changes

## Revisão v2.1
Consultar MIGRACAO.md, HOMOLOGACAO.md e executar `npm run release:check`.
