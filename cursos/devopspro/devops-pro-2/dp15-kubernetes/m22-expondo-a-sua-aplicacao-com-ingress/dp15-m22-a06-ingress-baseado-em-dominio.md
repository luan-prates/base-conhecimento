---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes"
modulo: "Expondo a sua aplicação com Ingress Controller (Nova versão"
aula: 6
titulo: "Ingress baseado em domínio"
duracao: "04:47"
status: transcrita
conteudo_id: 166
video_id: "2fed3a13-4fd4-4bb7-bfd2-3eadf4d10062"
temas: []
---

# Ingress baseado em domínio

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes](../dp15-kubernetes.md) › [Expondo a sua aplicação com Ingress Controller (Nova versão](dp15-m22-expondo-a-sua-aplicacao-com-ingress.md)

← [Ingress baseado em path](../m22-expondo-a-sua-aplicacao-com-ingress/dp15-m22-a05-ingress-baseado-em-path.md) · [Criando uma rota padrão](../m22-expondo-a-sua-aplicacao-com-ingress/dp15-m22-a07-criando-uma-rota-padrao.md) →

## Transcrição

**[00:00]** Então beleza, vamos pegar aqui agora e adicionar, no caso aqui eu vou adicionar para ter os dois, tanto o PF quanto o host. E deixa eu copiar aqui, nessa estrutura, eu vou copiar essa estrutura inicial só, aqui, do HTTP para baixo. Eu vou ter que alterar. Aí no caso aqui eu vou botar domínio, certo? Aqui eu vou manter. Esse carinha aqui eu posso tirar, né? Porque agora vai ser baseado em domínio, a regra. Então eu vou ter um rewrite, certo? E agora eu vou fazer o seguinte. Ao invés de tirar o HTTP, eu vou adicionar um cara aqui. E vou botar o host. Que eu vou definir, meu host que no caso eu vou pegar aqui vou botar aqui um subdomínio blue.127.0.0.1.nip.io certo e aqui o http eu vou botar aqui a mesma estrutura, botar aqui o pf, só que aqui no blue eu vou botar aqui o raiz, Green, certo? Copio aqui, Green.

**[01:26]** Simples assim, certo? Vou adicionar aqui o host, adiciono aqui o host junto do HTTP e a estrutura é a mesma. Aqui em host, só adiciono aqui o host. Se eu colocar aqui o 127.0.1.nip.io, ele não vai funcionar. Só se eu colocar o path, que aí eu tenho a combinação dos dois. Vamos ver na prática. Mas essa aqui é a definição utilizando um host específico. Certo? Vamos lá. Vou colocar aqui. Aplicar esse cara. Olha lá. Deu unchange. Aqui no caso, create. e vamos ver o que que vai acontecer, se eu vir aqui agora, cadê? Funciona, beleza? Mas se eu pegar esse carinha aqui, duplicar E botar raiz. Não vai funcionar. Olha lá. Não achou nada. Por quê?

**[02:25]** Porque ou eu coloco o barra green no final. Ou barra blue. Ou eu coloco agora o subdomínio. Green. Aí agora ele tem que pegar. Olha lá. Agora ele pega o verde. Se eu colocar aqui o blue. Ele vai funcionar com blue. Beleza? Então, agora, ou eu coloco o host blue.127.0.1.nip.io, ou green também, ou eu coloco o path. Então, dessas duas formas aqui, eu posso definir as minhas regras de rota, baseada em path ou baseada em domínio. E eu posso também fazer a combinação.

**[03:12]** Ok? Eu posso colocar aqui o seguinte. Posso colocar aqui barra, sei lá, teste. Aí, é claro, no caso aqui, eu teria que colocar rewrite target aqui nesse cara também colocar aqui a botar aqui barra teste a barra teste e vou aplicar posso fazer combinado dessa forma também o filho beleza aí esse cara agora não vai funcionar porque agora eu fiz combinação de domínio é o host mas o pet também não beleza assim ok deixa eu aplicar ok lá configura lá tá funcionando no esquema certo agora vou fazer o seguinte eu criei ali o blue o green com path e com subdomínio mas faltou o nginx o que o nginx vai ser aqui na minha solução ele vai ser a rota padrão caso eu não coloque nem qualquer domínio com path green ou blue e nem subdomínio blue e green ele vai ser a rota padrão qualquer outra url que eu colocar aqui vai ser redirecionada pra ele vamos fazer isso agora

---

← [Ingress baseado em path](../m22-expondo-a-sua-aplicacao-com-ingress/dp15-m22-a05-ingress-baseado-em-path.md) · [Criando uma rota padrão](../m22-expondo-a-sua-aplicacao-com-ingress/dp15-m22-a07-criando-uma-rota-padrao.md) →
