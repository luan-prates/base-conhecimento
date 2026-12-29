---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes"
modulo: "Expondo a sua aplicação com Ingress Controller (Nova versão"
aula: 5
titulo: "Ingress baseado em path"
duracao: "05:03"
status: transcrita
conteudo_id: 165
video_id: "aed937dd-200f-48af-ae83-7a07b3da8a6d"
temas: []
---

# Ingress baseado em path

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes](../dp15-kubernetes.md) › [Expondo a sua aplicação com Ingress Controller (Nova versão](dp15-m22-expondo-a-sua-aplicacao-com-ingress.md)

← [Ingress básico](../m22-expondo-a-sua-aplicacao-com-ingress/dp15-m22-a04-ingress-basico.md) · [Ingress baseado em domínio](../m22-expondo-a-sua-aplicacao-com-ingress/dp15-m22-a06-ingress-baseado-em-dominio.md) →

## Transcrição

**[00:00]** Agora nós vamos fazer a criação do Ingress de uma forma diferente. Primeiro, nós vamos ter agora um novo service, né? Vou adicionar, além do Blue, também o Green. Só que o acesso a esse serviço vai ser com uma regra baseada em Path. Não importa qual vai ser o domínio utilizado, mas sim o que vem depois do domínio. Se vier a barra Green, ele vai para o Green, e se vier a barra Blue, ele vai para o green. E se vier a barra blue, ele vai para o blue. Certo? Vamos fazer isso agora mudando aqui o ingress. Eu vou vir aqui. Primeiro eu vou deletar aqui esse ingress. Com CTR, delete. Menos F, ingress. Certo? Ah, já está aqui, já está vazio. Eu deletei antes, beleza.

**[00:46]** E agora eu vou alterar aqui o ingress. Primeiro eu vou mudar aqui de simples pra path, certo? E vou manter o ingress class name, aqui no caso eu já tenho uma regra apontando pro blue, esse cara eu vou alterar, porque agora eu quero que seja baseado no path Blue e aqui eu vou adicionar mais um né porque eu quero que seja também baseado no Green certo opa Green beleza e aqui no caso eu boto o Green ok salvei aqui né adicionei então alterei essa aqui, né? Adicionei então, alterei essa regra aqui e adicionei mais uma. Poderiam ser arquivos diferentes sem problema nenhum, poderia ter dois manifestos, um com blue e outro com green, certo?

**[01:36]** Mas aqui no caso eu não vou fazer isso. Aí eu executo, kubectl apply "-f ingress.yml path ingress created ok, vamos dar uma olhada agora como é que ficou se eu vir aqui 127.0.1.nip.io ele vai dar um not found por quê? porque agora putz, o path raiz não tem mais nada ele não tem nenhuma regra então ele vai dar not found se eu coloco o blue opa, deu aqui um not found aí é que está a parada putz, está certa a regra? está certa o redirecionamento? está mas você percebe o seguinte ele deu como not found por quê? porque deu erro, não foi no redirecionamento, foi na aplicação, por quê?

**[02:28]** o que que acontece? a minha aplicação, ela tá esperando um path barra, se eu vir aqui deixa eu colocar aqui pra representar, a minha aplicação ela tá esperando um path, que na verdade tanto o blue quanto o green estão esperando aqui um barra. Só que como eu alterei para a regra de redirecionamento ser aqui baseada no path green e blue, quando vai bater aqui nos meus servos, está batendo lá barra green e barra blue. Aí não existe essa URL na aplicação. Então eu tenho que fazer uma alteração no meu Ingress para chegar ali o barra green ou barra blue só que ele fazer uma reescrita nesse path e fazer um rewrite para chegar aqui como barra então o que que eu vou fazer aqui eu vou adicionar aqui em cima no metadata uma annotation onde eu especifico exatamente isso que é aqui deixa eu pegar aqui a minha annotation e adicionar que vai ser .ingress.kubernet.io .io .io ele vai fazer o rewrite aí eu venho aqui pá aplico alterou vamos ver agora agora

**[04:09]** sim que vai acontecer agora vai bater o blue mas na verdade ele vai dar um rewrite aqui e vai vir pro service correto se eu vir aqui em green mesma coisa a lá ele vai agora para o green porque eu botei o rewrite target aqui cadê? está aqui rewrite target sem isso ele não vai funcionar mas é por conta do ingress não é por conta da aplicação que não suporta essa URL que eu defini aqui, certo? Então, fica atento a isso quando você definir as regras de rota também. Pode ser que você precise colocar esse rewrite target, beleza?

**[04:56]** Então, agora eu vou mostrar como sim agora especificar com o host também.

---

← [Ingress básico](../m22-expondo-a-sua-aplicacao-com-ingress/dp15-m22-a04-ingress-basico.md) · [Ingress baseado em domínio](../m22-expondo-a-sua-aplicacao-com-ingress/dp15-m22-a06-ingress-baseado-em-dominio.md) →
