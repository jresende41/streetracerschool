# Street Racer School

Projeto pessoal de Jeferson Resende, criado para praticar desenvolvimento web após participar de um curso da Street Racer School. Este site é uma demonstração independente de portfólio. Para informações atualizadas sobre cursos e inscrições, consulte os canais da escola.

- [Demonstração publicada](https://streetracer.gruporsd.com.br/)
- [Site oficial da escola](https://www.streetracer.com.br/)
- [Calendário e inscrições da escola](https://streetracer.centrix.app.br/)

## O que o projeto explora

- Site responsivo com páginas de cursos, circuitos, agenda, metodologia, equipe, FAQ e guias sobre pilotagem.
- Geração estática em Python, com HTML, CSS e JavaScript nativos.
- SEO técnico com metadados, dados estruturados, sitemap e controles de indexação.
- Protótipo de formulário em função Vercel, com Turnstile, Upstash Redis e Resend previstos para um ambiente configurado.
- Integração com o calendário via links para o Centrix.

## Executar localmente

Requisitos: Python 3 e Node.js 22 ou superior. Para os testes de HTML, instale `beautifulsoup4` no ambiente Python.

```sh
npm run build
npm run dev
npm test
```

A prévia fica em http://localhost:8080/. O servidor estático local não executa a função Vercel. Os testes da função simulam os serviços externos.

## Estrutura

| Caminho | Conteúdo |
| --- | --- |
| `data/` | Configuração do site e referências de eventos |
| `assets/` | CSS, JavaScript e ícones usados na geração |
| `scripts/` | Geração do site, calendário e verificações de release |
| `public/` | Páginas e ativos gerados |
| `api/` | Função de contato para Vercel |
| `tests/` | Testes do HTML, do contato e da prévia local |

## Versão e publicação

Este repositório contém a versão **2.1.0**, desenvolvida como candidata a lançamento. A demonstração vinculada pode estar em uma revisão diferente. As integrações opcionais dependem de variáveis de ambiente. Consulte `.env.example` para os nomes das variáveis.

A escola e sua identidade visual pertencem aos respectivos titulares. A publicação oficial dos conteúdos depende da homologação da escola.

[Documentação técnica](DOCUMENTACAO.md) · [Homologação](HOMOLOGACAO.md) · [Migração](MIGRACAO.md) · [Roadmap](ROADMAP.md)
