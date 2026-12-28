---
tipo: aula
curso: "AI Designer"
disciplina: "Construindo sites profissionais com Astro"
modulo: "Colocando o site no ar"
aula: 3
titulo: "Seu endereço próprio: comprando e conectando um domínio"
duracao: "05:01"
status: transcrita
conteudo_id: 77990
video_id: "d0f9a2c9-ccb7-426c-817a-98a08f4af727"
temas: []
---

# Seu endereço próprio: comprando e conectando um domínio

[AI Designer](../../00-ai-designer.md) › [Construindo sites profissionais com Astro](../ad04-construindo-sites-profissionais-com-astro.md) › [Colocando o site no ar](ad04-m03-colocando-o-site-no-ar.md)

← [Publicando seu site na internet (deploy na Vercel)](../m03-colocando-o-site-no-ar/ad04-m03-a02-publicando-seu-site-na-internet-deploy-na-vercel.md) · [Atualizou, publicou: o fluxo definitivo de trabalho](../m03-colocando-o-site-no-ar/ad04-m03-a04-atualizou-publicou-o-fluxo-definitivo-de-trabalho.md) →

Material: <https://arttools2.com.br/material>

## Transcrição

**[00:00]** Agora que o nosso site já está publicado na Vercel, a gente tem um link público e qualquer pessoa com esse link consegue acessar o nosso site. Só que normalmente o nosso primeiro endereço vem com esse vercel.app e ele funciona, mas ele não parece ser um site profissional tendo isso aqui no nome. E é por isso que nessa aula eu vou te ensinar como a gente pode conectar um domínio personalizado aqui no nosso site. O domínio é o endereço próprio do teu site, é o que a pessoa vai digitar na internet para conseguir chegar no teu site. Pode ser o nome da tua empresa, pode ser o nome do teu projeto, pode até ser o teu nome se for o caso de um projeto portfólio, por exemplo. E na prática, comprar e conectar um domínio é muito simples. Eu vou ensinar como vocês podem escolher o próprio domínio e comprar um aqui na Super Domínios. Basta vocês escolherem um nome, no meu caso vai ser Artools2, então eu vou dar Enter e automaticamente o site vai pesquisar os domínios que estão disponíveis para mim.

**[00:48]** E está disponível esse artools2.com.br, R$39,00 para um ano, acho que está excelente, vou adicionar o carrinho e vou comprar esse domínio para mim. É só clicar em continuar, aqui ele vai pedir teu CPF ou CNPJ, se tu já tem uma conta tu pode clicar aqui em entrar, no meu caso eu já tenho uma conta. A gente só precisa clicar em concordar com os termos, clicar em finalizar, eu escolhi o método de pagamento Pix, mas tem outros métodos de pagamento ali. Pronto, eu já tenho acesso então a esse meu próprio domínio. Bom, então tu pode ver que o nosso domínio aqui já está ativo e se a gente clicar e pesquisar vai ver que não tem nada dentro desse domínio, ele está vazio. E é isso que a gente vai mudar agora. Então o que a gente precisa fazer é clicar aqui em gerenciar DNS e não se preocupa com esses números porque a Vercel vai te dar o passo a passo do que tu precisa colocar aqui.

**[01:34]** Então vamos voltar para a Vercel e a gente vai clicar aqui em add domain. E aí a gente vai ver que tem aqui o nosso projeto caneta blue.vercel, a gente tem inclusive a opção de comprar o domínio aqui pela própria Vercel, é só clicar aqui em buy. Aqui tu vai digitar o domínio que tu quer, por exemplo o rtools, rtools2, sei lá, e aqui ele tem, por exemplo, o rtools2.com é 11 dólares, rtools2.dev é 13 dólares. Então já tem várias opções aqui, é só tu comprar e automaticamente a Vercel vai configurar aqui tudo para ti. Como a gente adquiriu um domínio fora da Vercel, é isso que eu vou ensinar para vocês hoje aqui. É só a gente clicar aqui em add existing e vamos colocar aqui então o nosso domínio, que é rtools2.com.br. Esse foi o domínio que a gente acabou de adquirir e a gente vai colocar em add domain.

**[02:22]** O resto tu não precisa mexer muito, deixa só em add domain mesmo e pronto. O domínio já foi adicionado, mas está aqui em invalid configuration, ou seja, não está configurado corretamente. Por quê? Porque falta mudar os valores lá no domínio que a gente comprou. Então aqui ele está informando que o nosso A tem que apontar para o próprio domínio, é assim que simboliza o arroba, e colocar esse endereço do IP. Então a gente vai copiar esse endereço do IP, a gente vai voltar aqui na configuração do nosso domínio e a gente tem aqui o arroba, A e o registro. O IP está diferente, então a gente vai clicar aqui em editar registro e a gente vai substituir esse valor aqui pelo IP que a Vercel nos trouxe. Agora falta a gente alterar esse outro domínio que é o www.artools2.com.br. É bem simples, é só seguir o mesmo passo.

**[03:09]** É um CNAME com o nome www com esse valor. O que a gente vai fazer? Aqui a gente já tem um www apontando para o A e um valor do IP. Isso aqui a gente vai deletar. Pronto, esse registro já foi deletado, agora a gente vai clicar aqui em adicionar registro, a gente vai selecionar CNAME, vai escrever www e onde diz CNAME a gente vai colar esse valor que aparece na Vercel. Copia aqui o valor e cola. Confira. Bom, então agora a gente vai voltar ali para a Vercel e a gente vai dar um reload aqui nessa página para ver se está funcionando já. A próxima coisa que a gente vai fazer vai ser voltar aqui para o gerenciador de domínios e clicar em endereços de DNS. A gente vai clicar em utilizar DNS personalizado e aqui a gente vai colocar esses DNS que tem aqui da própria Vercel.

**[03:55]** ns1.vercel-dns.com e a mesma coisa só com o ns2 e a gente clica daí em alterar DNS. Pronto, o domínio já foi alterado com sucesso, então a gente pode voltar ali na Vercel. A gente vai dar um refresh. Bom, essa alteração pode demorar um pouco para se propagar pela internet, mas fica tranquilo que quando ela se propagar automaticamente isso aqui já vai ser ajustado. Quando ajustar aqui para mim eu volto e mostro para vocês o que acontece. Pronto, já funcionou aqui a nossa configuração, eu não mexi em mais nada e automaticamente os status já mudaram. Agora já mostra aqui para a gente que está uma configuração válida, ou seja, se a gente pesquisar rtools2.com.br o nosso site já vai estar funcionando, já está no ar e qualquer pessoa que digitar rtools2.com.br vai conseguir acessar o nosso site. E inclusive já está funcionando até mesmo no celular.

**[04:40]** Então eu digitei rtools2.com.br e eu já consegui acessar o site aqui pelo celular e está 100% funcional. Às vezes essa configuração funciona em poucos minutos ou até mesmo na hora, mas se começar a demorar um pouco não te assusta porque isso é normal. E na próxima aula para a gente fechar esse módulo eu vou ensinar como que tu pode atualizar esse projeto para quando quiser fazer alguma alteração no futuro.

---

← [Publicando seu site na internet (deploy na Vercel)](../m03-colocando-o-site-no-ar/ad04-m03-a02-publicando-seu-site-na-internet-deploy-na-vercel.md) · [Atualizou, publicou: o fluxo definitivo de trabalho](../m03-colocando-o-site-no-ar/ad04-m03-a04-atualizou-publicou-o-fluxo-definitivo-de-trabalho.md) →
