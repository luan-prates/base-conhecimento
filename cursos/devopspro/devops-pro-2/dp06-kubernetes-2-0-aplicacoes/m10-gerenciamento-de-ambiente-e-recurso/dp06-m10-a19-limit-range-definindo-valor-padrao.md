---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes 2.0 - Aplicações"
modulo: "Gerenciamento de Ambiente e Recurso"
aula: 19
titulo: "Limit Range - Definindo valor padrão"
duracao: "06:12"
status: transcrita
conteudo_id: 744
video_id: "1fa4b2d3-d9c9-4d1b-9bfd-15121a51588a"
temas: []
---

# Limit Range - Definindo valor padrão

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes 2.0 - Aplicações](../dp06-kubernetes-2-0-aplicacoes.md) › [Gerenciamento de Ambiente e Recurso](dp06-m10-gerenciamento-de-ambiente-e-recurso.md)

← [Limit Range - Introdução](../m10-gerenciamento-de-ambiente-e-recurso/dp06-m10-a18-limit-range-introducao.md) · [Limit Range - Definir valores mínimos e máximos](../m10-gerenciamento-de-ambiente-e-recurso/dp06-m10-a20-limit-range-definir-valores-minimos-e-maximos.md) →

## Transcrição

**[00:00]** Bom, então vamos ver como funciona aqui a primeira forma de utilização do Limit Range, que é definindo o valor padrão de Request e de Limit, caso o nosso pod não tenha ali definido, certo? Bom, eu tenho aqui o meu Cluster Kubernetes, que não tem nada rodando, é o Cluster Kubernetes da DigitalOcean. Eu vou abrir aqui o meu VS code e eu vou fazer o seguinte eu vou criar aqui um deployment para minha rodar uma aplicação eu no caso vou colar aqui na aplicação bluegreen deploy na nosso webcaller eu vou deixar o manifesto aí embaixo para você utilizar e se eu vir aqui e criar o deploy dessa forma da aplicação, o que que vai acontecer? Dessa forma que tá aqui eu não tenho definido nem o request e nem o limit, então esse cara vai estar sem nada, se eu vir aqui kubectl get pod, certo? Ele vai ter aqui criado, eu vou pegar aqui web kubectl describe pod, vou colocar aqui e a gente vai ter o nosso pod rodando aqui o container sem limite e sem request nenhum agora que eu vou fazer eu vou definir o limite range com a regra a regra default então eu vou criar aqui mais um arquivo e vou botar aqui é limite range ponto e emon aí você deve perguntar por favor isso mas pode colocar aqui é outro limite range junto aqui com o deployment colocar tudo

**[01:47]** junto bota separado é como o limite range ele não tá é junto com aplicação ele é uma configuração do kubernetes eu gosto de colocar separado certo então eu aqui no caso vou colocar dois arquivos. Mas a estrutura vai ser a mesma. Aqui é o API version. Vou colocar aqui o v1. O kind eu vou colocar como limit range. Certo? Metadata. Aqui, mesma coisa. Vou botar aqui o name. E aí eu coloco o valor padrão. E aqui eu coloco o spec, a especificação do limit range. Como eu disse, eu vou definir o valor default mínimo e máximo, o request e o limit.

**[02:35]** Então, aqui eu vou definir o limit. É importante, toda vez que eu criar uma regra no limit range, definir o a qual tipo vai ser especificado essa regra e aí eu posso colocar se vai ser container ou se vai ser o pode eu posso ter colocar a regra os dois no caso aqui como é valor de for eu vou colocar no caso aqui é contém, vou especificar para um container e aí eu vou botar aqui o valor default, certo? O default ele é referente ao resource limit, certo? Então é o valor máximo. E aí eu vou colocar aqui CPU, deixa eu colocar aqui 500 CPUs, memory, vou colocar aqui cpu deixa eu colocar aqui é 500 cpus é memory request ele é o resource request certo e aqui mesma coisa vou botar cpu 250 e aqui o memory eu vou colocar 32 então aqui eu botei que toda vez que um pod foi criado no meu cluster sem ter definido o resource request e o resource limit ele vai ter o request de 500 mili CPU e 64 megas de memória.

**[04:28]** Agora eu venho aqui, do um CRI, CUBICTR, apply, menos F, limit range e aplico. É importante o seguinte, como eu tenho aqui já um pod que já está criado, o limit range não vai valer aqui para esse cara. Por quê? Porque ele só vai entrar em ação no momento em que eu solicito a criação do objeto. Ou seja, quando ele passa pela autenticação, autorização e admissão. Ele tem que bater ali na admissão. autorização e admissão, tem que bater ali na admissão. Então, ou eu deleto aqui o meu deploy e crio de novo, eu posso vir aqui, pegar aqui, kubectl delete pod, executo, e aí ele vai passar pela admissão. Se eu vir aqui, kubectl get pod, beleza ó, ele vai começar a criar se eu vir aqui agora, ó kubectl describe pod executo e aí agora, ó, ele tem o limite de CPU de memória e também o request de CPU e memória definido no limit range, se eu vir aqui também no limit range cadê o kubectl get limit range eu consigo visualizar o que eu tenho aqui criado eu viro aqui kubectl describe limit range coloco aqui ele mostra pra mim a regra default e aqui também aqui também o de fogo e me bota de fogo e quais o de fogo e me certo então essa é a primeira opção de

**[06:11]** uso do limite range

---

← [Limit Range - Introdução](../m10-gerenciamento-de-ambiente-e-recurso/dp06-m10-a18-limit-range-introducao.md) · [Limit Range - Definir valores mínimos e máximos](../m10-gerenciamento-de-ambiente-e-recurso/dp06-m10-a20-limit-range-definir-valores-minimos-e-maximos.md) →
