---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes 2.0 - Aplicações"
modulo: "Ingress Controller"
aula: 9
titulo: "Ingress Baseado em domínio"
duracao: "13:11"
status: transcrita
conteudo_id: 793
video_id: "83981351-9480-4b62-bfd1-01fc79ad202d"
temas: []
---

# Ingress Baseado em domínio

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes 2.0 - Aplicações](../dp06-kubernetes-2-0-aplicacoes.md) › [Ingress Controller](dp06-m12-ingress-controller.md)

← [Default Backend](../m12-ingress-controller/dp06-m12-a08-default-backend.md) · [Executando na nuvem](../m12-ingress-controller/dp06-m12-a10-executando-na-nuvem.md) →

## Transcrição

**[00:00]** Agora sim, vamos trabalhar aqui com domínio. Lembrando, para você trabalhar com domínio e com subdomínios, é importante você ter ali o seu domínio ou utilizar o nip.io, principalmente se você está trabalhando aqui no ambiente local. Eu aqui vou utilizar o nip.io. Depois a gente vai fazer um vídeo, em seguida, com o ambiente de cloud, utilizando aquele domínio lá que eu registrei na GoDaddy. com o ambiente de cloud utilizando aquele domínio lá que eu registrei na goldaddy então primeiro vamos utilizar aqui o nip.io para montar o nosso exemplo para que você consiga sem é desembolsar com cloud certo então basicamente eu vou ter a mesma estrutura aqui tá então vou colocar aqui certo dessa forma beleza aqui eu vou botar é domínio certo e aqui eu vou adicionar as ruas e o que que muda aqui na defin com o meu HTTP, aqui em cima, junto com o HTTP, eu vou botar as minhas rotas.

**[01:13]** Então, eu junto com o HTTP, eu vou botar o meu host. Qual domínio que eu vou utilizar. No caso aqui, eu vou fazer o seguinte. Eu vou botar três domínios diferentes vou trabalhar com três subdomínios aqui diferentes eu vou colocar aqui o color.127.0.0.1.limp.io certo e aqui eu vou colocar o HTTP, certo? E aí a estrutura é a mesma daqui para baixo. Inclusive, eu vou utilizar esse cara aqui, esse carinha aqui, como exemplo.

**[01:58]** Ou melhor, esses dois caras aqui, como exemplo. Vou pegar aqui os doisés e vou colocar aqui em seguida certo esses dois pés aqui que eu utilizei aqui em cima e até besteira trouxe aqui junto e aí o que vai acontecer aqui no caso vou fazer uma combinação dos dois eu vou utilizar o subdomínio color.127.0.0.1.nip.io barra blue para ir para o webblue e aqui o barra green para ir para o green e é claro eu tenho que colocar aqui deixa eu até pegar aqui também a annotation dessa forma aqui vou pegar aqui ó e vou colocar esse cara certo e eu vou botar também outras regras de host eu vou pegar esse mesmo essa mesma inicial aqui na verdade eu vou pegar isso aqui tá esse bloco e vou adicionar aqui embaixo também colocar aqui ao invés de host color, eu vou botar blue.

**[03:11]** E ao invés de eu colocar aqui o barra blue, eu vou botar dessa forma aqui, barra, indo para o diretório raiz. E aí, em seguida, eu vou colocar aqui o green. Para quê? Para eu ir aqui para o green. Certo? Então, dessa forma, o que vai acontecer aqui? Deixa eu mostrar aqui. Eu, na hora de fazer aqui o meu direcionamento nos meus dois services, eu vou poder fazer aqui de três formas diferentes. Eu vou poder fazer aqui, primeiro com aquela regra de pep que tá aqui em cima na onde eu coloquei aqui é qualquer domínio barra blue certo é eu posso colocar aqui na o ponto cola o melhor o http dois Não vou botar aqui o http, mas eu poderia botar aqui, ó.

**[04:06]** color.127.0.0.1.nip.io Certo? Barra green. E aqui embaixo, barra blue. Certo? Ou eu posso acessar também dessa forma aqui ó o blue.127.0.0.1.nip.eu eu posso fazer dessas formas aqui acaba que essa primeira regra baseada em path já pegaria esse cara também mas a gente vai fazer aqui uma brincadeira a gente vai trocar esse cara eu vou deletar lá e a gente vai ver essas regras funcionando então basicamente por inserir aqui um domínio é simplesmente colocar aqui junto com http pass botar aqui a definição do host quando eu não coloco o roxo ele considera ali qualquer roxo certo é tão simples quanto isso é só uma linha a mais aqui no registro então agora se eu vir aqui ó cubctl apply-f inglês aplico aqui ele vai criar aqui a regra de domínio também então se eu pegar aqui .color.127.0.1, se eu fizer isso aqui, o que ele vai fazer?

**[05:30]** Ele vai lá para o default back-end, ele vai para o engine-x. Mas se eu colocar aqui o barra blue, ele vai lá para a minha página blue. Se eu colocar aqui o green, ele lá pro green cadê foi pro green ou então eu posso fazer o seguinte vem aqui ao invés de color vou botar o green ele vai lá pra minha página verde opa que isso opa peraí tem coisa errada. Vamos ver aqui o que aconteceu. Green, aqui, green, aqui ele foi blue. Deixa eu ver. Aqui foi o host correto.

**[06:16]** Vamos ver aqui. Peraí que posso ter feito besteira aqui. Vamos ver o blue. Vamos ver aqui. Ah, ele está indo aqui pro o engenhar aqui tá certo vamos ver aqui no caso ele foi põe de nexo mudar deixou comentar aqui pra ver se ele vai é alterar que lá, deixa eu ver aqui, vamos aplicar, ok, opa, não, tem que deletar primeiro kubectl, delete, "-f", ingress, certo? Beleza, ela deletou todos.

**[07:14]** Vamos tirar aqui o default, pode ser a ordem aqui de criação, kub, Apply, "-f", vou colocar aqui Ingress, vamos lá, atualizo, não, não pegou, então não é ordem, também não deveria ser, não deveria aparecer esse problema de ordem, mas vamos dar uma olhada aqui, beleza, blue, aqui está na mesma estrutura, path, aqui no prefix, no blue, beleza, deixa eu aplicar aqui de novo, deixa eu dar um apply, beleza, aqui o domínio, Então, apply, beleza, aqui o domínio.

**[08:06]** Vamos dar uma olhada aqui no domínio, o que aconteceu. Cube CTR, get ingress, está aqui. E apareceu aqui, o color, o blue, opa, deixa eu pegar aqui, deixa eu só diminuir aqui um pouco, o color, o blue, blue o green aqui tá tudo certo agora deixa eu dar um describe pra ver aqui o que aconteceu describe opa describe aqui né faz certo dá certo né botar aqui de novo describe ingress vamos dar uma olhada aqui blue beleza e vai apontar aqui para o blue aqui para o green para o green aqui no color no path beleza aparentemente não tem problema cara vamos dar uma olhada aqui o que que aconteceu ele tá direcionando para o Nginx. Deixa eu ver aqui novamente.

**[09:08]** Deixa eu pegar aqui. Ele não está considerando aqui o meu domínio. Aqui, deixa eu ver. Barra. Não. Aqui o Gwin está funcionando. Vamos ver aqui a ordem. Deixa deixa eu colocar essa ordem aqui em cima vamos colocar aqui a ordem, porque a ordem aqui afeta, beleza vamos dar uma olhada agora Certa, beleza, vamos dar uma olhada agora. Beleza, vamos lá. Também não foi. Por que você está indo para o Nginx?

**[09:56]** Vamos tentar entender aqui. Ah, peraí, deixa eu ver uma coisa. Deixa eu ver uma coisa aqui. Ah, olha só, Olha só o detalhe. Olha só onde é que está o problema. E eu vou deixar aqui gravado, inclusive, para vocês verem o problema. O que aconteceu? Na verdade, o color aqui, ele não estava indo por conta da regra do domínio color. Ele estava indo pela regra aqui, ó, do path. Por quê? Porque aqui embaixo, ó, olha aqui, eu não coloquei o ingress class. Olha lá. Então, cara, isso aqui é muito importante tá em seguida. Eu copiei, colei, deu mole. Eu vou deixar aqui pra vocês verem o problema, verem por que que deu ruim pra vocês entenderem o problema, verem por que deu ruim, para vocês entenderem.

**[10:47]** Certo? Então, vamos lá. É importante, inclusive, conferir sempre. Então, vou aplicar. Beleza. Vamos lá. Agora eu atualizo. Ah, agora foi. Agora foi. Beleza? Então, a gente viu que realmente essa regra aqui do ingress path, ele acaba anulando esse color aqui. E eu mudei aqui a ordem dos hosts aqui dos paths, porque pode acontecer de realmente a regra afetar se bater aqui primeiro em um que obedeça aqui uma a regra do doente ponte ele vai aqui no primeiro seguindo essa a regra aqui tá é importante isso como é um endnex no endginx é a mesma coisa, então é importante colocar sempre a regra mais genérica aqui no final então eu vou fazer o seguinte, eu vou matar aqui novamente, eu vou dar um delete, vou comentar aqui o path, vou deixar aí comentado né porque acaba que ele influencia lá no color vou comentar esse carinha aqui, beleza, e vou aplicar de novo, cadê, dou no apply, aí beleza, aqui ó, ele vai continuar pro green, aqui continuar pro blue,

**[12:30]** aqui ele não vai funcionar, aí vai dar ruim, vai aqui deveria ir pro default, na verdade, que é o nginx, beleza, foi pro nginx, e agora vamos fazer o teste aqui ó de color ponto aqui vai põe de net mas se eu pegar aqui e botar no boom ele vai o bolo certo então é assim que eu configuro aqui o domínio aqui no inglês controle definindo aqui o meu ingress. Agora, vamos ver esse cara funcionando no ambiente de nuvem.

---

← [Default Backend](../m12-ingress-controller/dp06-m12-a08-default-backend.md) · [Executando na nuvem](../m12-ingress-controller/dp06-m12-a10-executando-na-nuvem.md) →
