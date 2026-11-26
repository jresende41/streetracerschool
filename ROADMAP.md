# Roadmap consolidado · plano de lançamento e crescimento

| Etapa | Entregue no código | Dependência para concluir |
|---|---|---|
| v1.1 UI/UX | Design responsivo, menu, navegação mobile, hierarquia de CTAs, FAQ | Aprovação de identidade real, imagens e teste HTTP |
| v1.2 Leads | API Resend + antispam + validações + fallback | Credenciais, domínio remetente, testes reais, retenção e responsável comercial |
| v1.3 SEO | 26 páginas, schema, sitemap, canonical, redirects iniciais, verificação configurável | Aprovação de conteúdo, inventário Wix completo, GSC, Bing, IndexNow, revisão SEO e publicação |
| v1.4 Marketing | GA4 opt-in, eventos de conversão, plano editorial | ID Analytics, consentimento, homologação, aprovação de campanhas |
| v1.5 Calendário | Centrix como fonte oficial, destaque, filtro, snapshot validável com expiração | Feed oficial se desejarem sincronização contínua; atualmente link direto é confiável |
| v2.0 Plataforma | Site, artigos, equipe, contato, área do aluno por link | Decisões sobre CRM, integração Centrix e loja/legado; não duplicar gestão de turmas |

## Go-live (um deploy, apenas após autorização)
1. Direção confirma marca, ativos e autorização de imagens, catálogo, contatos e política de privacidade; revisar conteúdo técnico, especialmente segurança e público-alvo.
2. Definir domínio final e inventário URLs (site oficial, loja, área do aluno e integrações). Preservar rotas/checkout, DNS e e-mail. Revisar redirecionamentos permanentes e rollback. Se loja não migrar, resolver hospedagem antes de trocar domínio.
3. Provisionar e-mail Resend, Turnstile e Redis, com chaves no ambiente autorizado; testar em ambiente local com mocks e em ambiente seguro com credenciais de teste. Validação real sem novo deploy exige ambiente local ou infraestrutura autorizada.
4. GA4, Search Console, Bing: criar/obter acessos da escola, tokens de verificação e configurações. Perfil da Empresa no Google apenas se elegível; confirmar dados. Planejar atribuição Centrix.
5. Testar e homologar todas as páginas, desktop/mobile, teclado, leitores de tela, contrastes, 404, validação API, segurança, headers/CSP, links externos, responsividade e performance. Alvos Lighthouse SEO 100, performance ≥95, LCP ≤2,5s, INP ≤200ms, CLS ≤0,1 (não medidos).
6. Solicitar autorização única para publicação. Gerar config de release, publicar, checar DNS/HTTPS, logs, rotas, indexação/robots e formulários, entregar URLs e evidências. Submeter sitemap e IndexNow após validação. Rollback se P0 falhar.

## Estratégia de 90 dias pós-lançamento
**Dias 1–15:** baseline Search Console/Bing; mapa de consultas por intenção; rastrear cliques de calendário e WhatsApp; garantir consistência do Instagram, bio e domínio. Corrigir erros de cobertura; revisar palavras-chave reais sem inventar volumes.
**Dias 16–30:** publicar guias revisados por instrutores, 2 por semana, com autoria e fotos autorizadas. Priorizar 'curso de pilotagem de moto', 'curso de pilotagem de moto SP', 'curso de pilotagem Limeira', 'curso personal de pilotagem', 'curso de pilotagem para iniciantes', 'quanto custa curso de pilotagem'. Evitar competir com a própria Home: cada URL tem intenção principal.
**Dias 31–60:** parcerias com lojas, concessionárias, portais, autódromos; conteúdo original de preparação, bastidores e relato autorizado de aluno. Solicitar avaliações autênticas quando aplicável. Reels com CTA Centrix; UTM em canais sociais; não inserir UTM em links internos. Campanha Google Ads somente mediante orçamento aprovado; campanhas de intenção de compra, palavras negativas e landing page correspondente.
**Dias 61–90:** priorizar páginas com impressões e baixo CTR; atualizar títulos e conteúdo; analisar motivos de perda no WhatsApp; melhorar páginas de circuito com informações verificadas. Medir conversão por turma via Centrix e relatório comercial. Expandir só para locais de atuação comprovada.

## KPIs
Impressões, CTR, cliques orgânicos, posição média por cluster, páginas indexadas, cliques no calendário, contatos iniciados, leads aceitos, matrículas confirmadas, taxa lead→matrícula, receita atribuída quando disponível, custo de aquisição se houver mídia. Metas quantitativas após baseline e capacidade comercial. Nenhuma garantia de posição #1. O objetivo comercial é aluno inscrito, não tráfego isolado.

## Conteúdo editorial e redes
- Segunda: guia com dúvida real (equipamentos, preparação, preço, modalidade).
- Quarta: bastidores, explicação curta do instrutor, vídeo original.
- Sexta: agenda oficial, convite para próxima turma; não anunciar vagas sem validação.
- Pós-evento: relato com fotos autorizadas, aprendizados, depoimentos consentidos, link para próxima turma.
