---
tipo: aula
curso: "Engenharia de Software em IA Aplicada"
disciplina: "Ferramentas de IA para DevOps"
modulo: "Módulo 13"
aula: 11
titulo: "IA OFFLINE COM OLLAMA NO KUBERNETES (PT-2)"
formato: video
duracao: "06:45"
status: transcrita
video_id: "6a287edd0279b8afcb0a253f"
temas: []
---

# IA OFFLINE COM OLLAMA NO KUBERNETES (PT-2)

[Engenharia de Software em IA Aplicada](../../00-curso.md) › [Ferramentas de IA para DevOps](../d06-ferramentas-de-ia-para-devops.md) › [Módulo 13](d06-m13.md)

← [IA OFFLINE COM OLLAMA NO KUBERNETES (PT-1)](../m13/d06-m13-a10-ia-offline-com-ollama-no-kubernetes-pt-1.md) · [O QUE PODEMOS FAZER COM IA EM DEVOPS? (PT-1)](../m13/d06-m13-a12-o-que-podemos-fazer-com-ia-em-devops-pt-1.md) →

## Transcrição

**[00:08]** Então tem essa diferença né aqui tem os serviços né que tem os serviços tem os né o inglês trabalha na camada 7 então ele vai trabalhar com roteamento vai trabalhar com tls vai trabalhar já ali com com o roteamento final ali da sua aplicação com PFs etcétera enquanto o serviço ele é camada 4 vai mais expor ali né expor porta enfim então ele é 1 pouco mais baixo nível ali do que o inglês o inglês por exemplo é o clássico que inclusive está sendo depreciado que é o inglês né que ele faz o trabalho de né que é pegar ali aquele roteamento fazer o redirecionamento trabalhar com aquele path de URL assim por diante né eu tenho os configmaps também tem o Secrets né dá para ver aqui que eu tenho a Secret da do Nexus aqui né? Aquela Secret do meu Block API que né? Eu consigo ver quais são as cluster Rolls as cluster road binges que são o que né?

**[01:10]** Rolls são as regras e são você a taxa né você faz 1 anexo entre o usuário e a regra né? Então você consegue fazer esse link entre os 2 né? Service account né? Então tem várias coisas aqui e eu consigo ver e eu consigo ter essa dimensão por exemplo né? E aqui eu estou vendo o mas eu poderia estar olhando todos os né? Então ah em todos os eu tenho 1 rodando, eu tenho 5 rodando bem e 1 que está em falha. Então isso aqui é bem legalzinho de vocês darem 1 olhada tá? É só jogar mini clube dashboard que ele vai baixar a imagem doc que ele vai mostrar para vocês direto no browser de vocês já vai abrir automático beleza então voltando aí para o para o foco da aula que eu vou fazer então agora é eu vou mostrar para vocês esse olhama né então eu tenho serviço que é o que vai expor a minha aplicação do olhama ele vai rodar na porta 11 4 em 4 que nem eu falei e eu vou baixar aqui 1 imagem que é a imagem do olhama olhama latesth né a gente não colocou aquele lance de image pull never né então ele vai catar na internet ele vai catar muito provavelmente no dockerhub essa imagem aqui eu estou limitando aqui memória e tal eu fiz isso para ver se funcionava mas mesmo assim não funcionou muito bem e aí eu vou colocar aqui então e vou botar olhama. E aí ele já está deploiado né ele já está aqui se eu der 1 get svc eu vou ver aqui que eu tenho 1 serviço do olhama no cluster ipe XYZE eu

**[02:51]** tenho aqui também né se eu der aqui 1 eu tenho meu olhema pendeing por que que ele tá pendeing porque ele não tem recursos suficientes como a gente viu no mini clube dashboard de CPU e de node então o que que seria ideal criar 1 mini clube maior com mais recursos de CPU memória porque mesmo eu tendo excluído alguns deployments e serviços daqui job etc tendo deixado o cluster quase que liso não deu muito certo ele não subiu de jeito nenhum beleza? Mas o que que esse cara faria basicamente né? Ele ia rodar dentro, eu poderia me conectar com o Nexus e fazer ali né 1 pro olhama pra ver se eu consigo ter contato entre o Nexus e o meu olhama né então por exemplo ah pedi as tags do meu olhama ali na 11 4 3 4 e eu podia fazer perguntas né por exemplo aqui eu vou perguntar aqui pra minha máquina né eu eu poderia fazer, eu estou fazendo localmente né? Mas eu vou rodar aqui, olá você está rodando no cluster da Camila? E aí eu vou pedir essa informação. Bom como vocês podem ver até por isso né que não que eu não consegui rodar dentro do Kubernetes né é 1 arquivo gigantesco a gente tem aqui 5 giga e ele ainda está baixando mais algumas coisas, então realmente é 1 arquivo bem grande, mas eu fiz 1 pergunta

**[04:34]** que é 1 pergunta que teoricamente eu ia fazer para o próprio cluster ali, para o meu olhama rodando dentro do meu cluster com o Bernetis, que é essa pergunta aqui né você está rodando no cluster da Camila? E aí aqui olha, ele não está rodando dentro do meu cluster porque ele está na minha máquina local né mas ele me respondeu, sim estou rodando em 1 cluster de servidores para atender a 1 grande demanda de visuais ele entendeu que eu estava perguntando pra ele morri, é, estamos comprometidos com a segurança e confiabilidade que bonitinho, então nossos servidores são constantemente atualizados e monitorados, Mas como você sabia disso? Estou curioso. Bom, então como eu vinha falando né ele não é 1 cluster é muito grande então por exemplo se eu botar aqui né a capacidade do meu cluster até está aqui né se eu descrever 1 nó aí eu só tenho 1 nó o meu cluster né?

**[05:23]** Você vai ver que a quantidade de memória dele é bem pequena a quantidade de CPU é bem pequena então, ficaria muito difícil trabalhar com o Lhama que só para fazer 1 download ali né foi 5 giga para trabalhar com ele você baixar isso dentro do cluster ia ficar meio complicado né? Mas enfim fica aí a dica para vocês trabalharem então com 1 fórmula offline dentro do Kubernetes que como a gente já viu, traz essa confiabilidade, traz também 1 outra alternativa se vocês quiserem ou olhando é 1 projeto que a galera está sempre falando aí quando fala de a quando fala de agentes e quando fala de llms principalmente então vale vocês darem 1 olhada também fala e quando a galera fala muito também de ais projeto beleza então fica aí essa dica da nossa aula 13.5 e a nossa aula 13.6 vai ser mais 1 batepapo aí tá galera sobre o que que eu tenho visto de IA o que que eu recomendo para vocês estudarem isso enquanto quem trabalha com, beleza? Então até a nossa final final última versão final aula, valeu? Vai.

---

← [IA OFFLINE COM OLLAMA NO KUBERNETES (PT-1)](../m13/d06-m13-a10-ia-offline-com-ollama-no-kubernetes-pt-1.md) · [O QUE PODEMOS FAZER COM IA EM DEVOPS? (PT-1)](../m13/d06-m13-a12-o-que-podemos-fazer-com-ia-em-devops-pt-1.md) →
