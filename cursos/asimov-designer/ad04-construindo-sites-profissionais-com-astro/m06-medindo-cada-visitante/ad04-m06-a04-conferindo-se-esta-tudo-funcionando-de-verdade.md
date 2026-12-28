---
tipo: aula
curso: "AI Designer"
disciplina: "Construindo sites profissionais com Astro"
modulo: "Medindo cada visitante"
aula: 4
titulo: "Conferindo se está tudo funcionando de verdade"
duracao: "01:42"
status: transcrita
conteudo_id: 78013
video_id: "890335df-a799-4e0e-9a8b-c8f78a98c2d6"
temas: []
---

# Conferindo se está tudo funcionando de verdade

[AI Designer](../../00-ai-designer.md) › [Construindo sites profissionais com Astro](../ad04-construindo-sites-profissionais-com-astro.md) › [Medindo cada visitante](ad04-m06-medindo-cada-visitante.md)

← [Instalando o pixel da Meta](../m06-medindo-cada-visitante/ad04-m06-a03-instalando-o-pixel-da-meta.md) · [Do formulário direto para uma planilha](../m06-medindo-cada-visitante/ad04-m06-a05-do-formulario-direto-para-uma-planilha.md) →

Material: <https://arttools2.com.br/material>

## Transcrição

**[00:00]** Pessoal, talvez essa aula seja a mais importante desse módulo. Até aqui a gente já instalou o Tag Manager do Google e o Google Analytics. E também a gente instalou o Metapixel. Só que falta configurar os eventos do Pixel, assim como a gente configurou lá no Analytics. Então, é só a gente clicar aqui em Configurar Eventos. A gente vai adicionar o nosso site aqui. Clicar em Adicionar Eventos. Falta o https:// e agora sim, Adicionar Eventos. Então, ele já abriu aqui o nosso site, tá? E quais eventos que a gente vai medir? O mesmo que a gente colocou lá no Analytics. Então, aqui eu vou clicar em Avise-me e eu quero que o evento seja ativado. Automaticamente, ele já detectou ali o SubscribedButtonClick, que é exatamente esse evento que eu quero medir. Então, basta a gente pedir aqui pra IA fazer isso pra gente. Configure o botão de Avise-me para funcionar como um evento no Metapixel, assim como já funciona no Analytics.

**[00:55]** E pronto, ela já fez isso pra gente. Agora, o que a gente tem que fazer? Atualizar o nosso código de novo. Git Add, ponto, pra garantir que vai subir tudo. Git Commit e o nome da nossa alteração, ajustando o pixel. E Git Push. Pronto, agora o nosso site já foi atualizado até na VCL. É só a gente dar um reload aqui e a gente vai conseguir ver se esse evento foi devidamente configurado ou não. É só você clicar aqui em Avise-me. Ele já identificou ali três eventos e um deles é o click Avise-me, que foi justamente o que a gente acabou de configurar ali no código. Então pronto, a gente já tem o Metapixel funcionando e a gente já tem o Analytics funcionando. Só falta fazer o formulário funcionar, é verdade. Então é justamente isso que a gente vai fazer na próxima aula. A gente vai configurar esse formulário pra conseguir capturar os dados e colocar numa tabela do Excel em tempo real quando alguém preencher isso aqui.

---

← [Instalando o pixel da Meta](../m06-medindo-cada-visitante/ad04-m06-a03-instalando-o-pixel-da-meta.md) · [Do formulário direto para uma planilha](../m06-medindo-cada-visitante/ad04-m06-a05-do-formulario-direto-para-uma-planilha.md) →
