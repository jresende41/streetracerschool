"""Read-only release gate; never outputs secret values."""
import json, os, pathlib, re, sys
root=pathlib.Path(__file__).resolve().parents[1]; s=json.loads((root/'data/site.json').read_text()); blockers=[]
for key,label in [('approvedBrandAssets','Autorização de identidade e imagens'),('approvedContent','Aprovação editorial e catálogo'),('approvedMigration','Migração Wix, loja e e-mail'),('approvedPrivacyPolicy','Política de privacidade aprovada')]:
    if s.get(key) is not True: blockers.append(label)
for key,label,pat in [('privacyController','Identificação do controlador',r'.+'),('privacyEmail','Canal de privacidade',r'[^\s@]+@[^\s@]+\.[^\s@]+'),('turnstileSiteKey','Chave pública Turnstile',r'.+'),('gaId','ID GA4',r'G-[A-Z0-9]+'),('googleVerification','Verificação Search Console',r'.+'),('bingVerification','Verificação Bing',r'.+'),('indexNowKey','Chave IndexNow',r'[a-fA-F0-9]{8,128}')]:
    if not re.fullmatch(pat,str(s.get(key,''))): blockers.append(label)
for key,value in s['photos'].items():
    if not value.startswith('/assets/') or not (root/value.lstrip('/')).is_file(): blockers.append('Imagem oficial local: '+key)
for key in ('CONTACT_ALLOWED_ORIGIN','TURNSTILE_HOSTNAME','TURNSTILE_SECRET','UPSTASH_REDIS_REST_URL','UPSTASH_REDIS_REST_TOKEN','RESEND_API_KEY','CONTACT_FROM','CONTACT_TO'):
    if not os.environ.get(key): blockers.append('Variável de ambiente: '+key)
if os.environ.get('RELEASE_APPROVED')!='yes': blockers.append('Flag RELEASE_APPROVED')
print('RELEASE:', 'BLOQUEADO' if blockers else 'CONFIGURAÇÃO COMPLETA — ainda exige homologação real')
for b in blockers: print(' - '+b)
print('Nenhum segredo exibido; nenhuma alteração/deploy efetuado.');sys.exit(bool(blockers))
