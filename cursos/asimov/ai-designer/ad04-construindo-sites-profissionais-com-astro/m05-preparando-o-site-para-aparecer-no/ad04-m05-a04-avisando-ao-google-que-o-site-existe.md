---
tipo: aula
curso: "AI Designer"
disciplina: "Construindo sites profissionais com Astro"
modulo: "Preparando o site para aparecer no Google"
aula: 4
titulo: "Avisando ao Google que o site existe"
duracao: "04:22"
status: transcrita
conteudo_id: 78008
video_id: "7a887df4-5101-49a2-b81d-1ff33448ee79"
temas: []
---

# Avisando ao Google que o site existe

[AI Designer](../../00-ai-designer.md) › [Construindo sites profissionais com Astro](../ad04-construindo-sites-profissionais-com-astro.md) › [Preparando o site para aparecer no Google](ad04-m05-preparando-o-site-para-aparecer-no.md)

← [SEO também existe dentro da página](../m05-preparando-o-site-para-aparecer-no/ad04-m05-a03-seo-tambem-existe-dentro-da-pagina.md) · [A central que organiza suas medições: GTM do zero](../m06-medindo-cada-visitante/ad04-m06-a01-a-central-que-organiza-suas-medicoes-gtm-do-zero.md) →

Material: <https://arttools2.com.br/material>

## Transcrição

**[00:00]** Publicar um site não significa que o Google vai encontrar todas as suas páginas e, inclusive, ele imediatamente. Ele pode descobrir os endereços com o tempo, conforme as pessoas vão utilizando o teu site. Mas a gente pode organizar melhor essas informações e informar logo pro Google que essas páginas existem. Nessa aula a gente vai trabalhar com três elementos diferentes. O sitemap, o arquivo roberts.txt e o Google Search Console. O sitemap, como o próprio nome já diz, é como se fosse um mapa com todas as rotas que o teu site fornece. Esse arquivo apresenta os endereços que a gente considera importantes e também ajuda os mecanismos de busca a entender a estrutura do nosso projeto. No Astro a gente pode gerar esse arquivo automaticamente através das nossas rotas. E basta a gente pedir para a IA fazer o seguinte, gere o nosso sitemap.

**[00:45]** E pronto, a IA automaticamente já vai gerar o nosso sitemap. Um outro arquivo importante é o roberts.txt. Ele fornece orientações sobre quais áreas do nosso site podem ser acessadas por rastreadores. E também pode informar aonde o nosso sitemap está localizado. E o roberts.txt também pode ser facilmente criado através da inteligência artificial. E se a gente olhar aqui o resultado da IA, quando a gente pediu o sitemap, já vai dar para ver que ela criou o nosso roberts.txt. Caso ela não crie o roberts.txt automaticamente quando tu pediu o sitemap, é só pedir, crie o nosso roberts.txt. E é simples assim, agora a gente já tem os nossos dois arquivos fundamentais para o nosso site aparecer cada vez mais nas buscas do Google. Mas óbvio que para isso funcionar, a gente tem que atualizar o nosso site de novo lá no GitHub.

**[01:30]** Usando aqueles três comandos que vocês já viram através das outras aulas. Que é o git add ponto, para garantir que todos os arquivos novos subam junto para o GitHub. git commit menos am e o nome da mudança, que no nosso caso é melhorando o SEO. E o git push, para garantir que tudo suba lá para a versão. Agora que a gente tem esses dois arquivos, a gente vai ter que entrar no site Google Search Console. Essa é a ferramenta que vai permitir verificar que o site realmente pertence a gente. A gente vai enviar o sitemap e verificar como que as nossas páginas estão se comportando e sendo interpretadas pelo Google. É só a gente clicar aqui em Start Now, e aqui a gente vai jogar a nossa URL. Que no nosso caso é artools2.com.br. E clica em Continuar.

**[02:16]** Pronto, agora o Google nos forneceu mais um arquivo muito importante. Esse arquivo vai garantir que esse site realmente seja nosso. Então, baixa ele e a gente vai colocar esse arquivo junto aqui na pasta public. Assim, quando o Google verificar o nosso site e achar esse arquivo, ele vai ter certeza que o site realmente é nosso. Então, novamente, dá o git add ponto, git commit e o git push, para garantir que tudo vai subir lá para o GitHub. Pronto, agora a gente só vai esperar alguns minutos para garantir que o nosso site atualize lá na Vercel. E a gente vai clicar nesse botão Verify para ver se funcionou. Pronto, já foi atualizado ali na Vercel. Então, é só a gente clicar aqui em Verify. O Google já está verificando se o site realmente é nosso. Ele conseguiu verificar e funcionou. E agora a gente vai então para a nossa propriedade. Aqui a gente vai conseguir ver quais páginas que o Google encontrou, o nosso sitemap, ele consegue ver alguns insights, performance...

**[03:07]** Mas leva um tempinho para aparecer todos os dados aqui. É normal. E agora, se a gente clicar aqui em Try PageSpeed Insights, a gente vai conseguir ver a nossa nota do site após as mudanças que a gente fez de otimização no módulo anterior e após as modificações que a gente fez de SEO agora. Então, é só clicar em Try PageSpeed Insights e automaticamente a gente já vai cair naquela página onde a gente estava analisando os dados anteriormente. A nossa nota de SEO ainda está um pouco baixa, está em 69. Então, a gente vai ver as dicas que o próprio Google está nos dando e pedir para ir a melhorar. Que no caso é Page Is Blocked From Indexing. Ele está falando que alguma página está bloqueada. Então, perfeito. Eu vou jogar isso aqui na IA e pedir para ela arrumar. Corrija esse erro. A IA já terminou de corrigir aquele erro que eu colei do Google.

**[03:54]** E é só rodar aquele mesmo comando de novo. git add . git commit -m ajustes do Google e git push. E pronto. Agora o nosso site tem 99% de performance, 100% de acessibilidade, 100% de melhores práticas e 100% de SEO. Ou seja, o nosso site está com a maior nota possível que um site pode ter. Agora, no próximo módulo, a gente vai instalar e configurar algumas ferramentas de medição. Justamente para acompanhar quantas pessoas estão conseguindo ver o nosso site. E também a gente vai aprender a conectar um formulário em alguma tabela.

---

← [SEO também existe dentro da página](../m05-preparando-o-site-para-aparecer-no/ad04-m05-a03-seo-tambem-existe-dentro-da-pagina.md) · [A central que organiza suas medições: GTM do zero](../m06-medindo-cada-visitante/ad04-m06-a01-a-central-que-organiza-suas-medicoes-gtm-do-zero.md) →
