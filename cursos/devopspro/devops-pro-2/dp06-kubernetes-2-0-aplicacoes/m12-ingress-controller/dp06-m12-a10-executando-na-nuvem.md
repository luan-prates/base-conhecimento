---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes 2.0 - Aplicações"
modulo: "Ingress Controller"
aula: 10
titulo: "Executando na nuvem"
duracao: "09:37"
status: transcrita
conteudo_id: 794
video_id: "24bbc89c-2300-4c92-9c94-2d92855c70c1"
temas: []
---

# Executando na nuvem

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes 2.0 - Aplicações](../dp06-kubernetes-2-0-aplicacoes.md) › [Ingress Controller](dp06-m12-ingress-controller.md)

← [Ingress Baseado em domínio](../m12-ingress-controller/dp06-m12-a09-ingress-baseado-em-dominio.md) · [Introdução](../m13-ciclo-de-vida-do-pod/dp06-m13-a01-introducao.md) →

## Transcrição

**[00:00]** Bom, então agora vamos fazer o seguinte, vamos montar esse mesmo ambiente, onde nós configuramos aqui o Ingress para acessar as nossas aplicações, só que agora no ambiente de cloud. Eu tenho aqui, já criado, um cluster Kubernetes, opa, demorou para sair, mas um cluster Kubernetes aqui na DigitalOcean, da mesma forma que eu fiz antes com você instalando lá o Nginx Ingress Controller e tudo mais. Então, você pode também fazer isso no ambiente do Azure, da AWS, não importa. A gente vai fazer isso mais na frente no curso, mas você pode ir fazendo aí caso você queira. Aqui no caso, eu já tô com ele configurado aqui ó cubctl get nodes opa get nodes certo e eu também tenho aqui járess nginx", ele vai rodar aqui, ele vai estar aqui rodando e já com o IP público para eu poder utilizar.

**[01:17]** Lembrando, ao invés de eu ficar criando vários services do tipo load balancer, tudo vai vir agora a partir desse IP público aqui certo então além de ter essa configuração eu preciso vir aqui no meu registro de domínio do gerenciador de DNS do meu domínio e apontar aqui na o meu registro a que é o registro do meu domínio aqui o ip do enginex ingress controller certo e como eu vou trabalhar aqui no caso com alguns subdomínios na cadeia aqui deixou botar aqui sobre aqui o meu verso code eu vou trabalhar aqui com alguns subdomínios, o color e o blue, cadê?

**[02:07]** Aqui, o blue e também aqui o green e também o color, eu tenho que colocar lá também aqui no registro, só que como CNames. Eu poderia colocar aqui com o nip.io utilizando o IP do Nginx Ingress Controller? Poderia, mas aqui eu quero mostrar para você o ambiente já utilizando o domínio, rodando aplicações, o mais próximo que você vai utilizar em produção. Então eu vou vir aqui, certo? E vou colocar aqui o meu o meu sename vou botar aqui o do green o color e o blue aqui no caso aqui ó o green e aí eu vou apontar direto para o meu domínio opa vou botar aqui sename né salvar opa ele apagou aqui pera aí vou botar aqui o arroba. Ok.

**[03:06]** Beleza. Green. Vou botar aqui também o CNAME. O Blue. Apontar aqui para o domínio também. Salvar. E aqui também. Colocar aqui o novo registro. Botar aqui o CNAME. Colocar aqui o color. E. Botar aqui o CNAME. Colocar aqui o color. E aqui o valor. E salvar também. Certo? Olha lá. Foi. Está aqui. Blue, color, green. O teste está aqui. Vou deixar apagar esse cara para não ficar aqui de bobeira. bobeira e aí eu poderia agora alterar aqui pra pegar o Fabrício Verones.com deixa eu colocar aqui onde está aqui o 127.0.0.1.nip.io eu vou colocar o meu domínio Fabrício Veronese aqui eu vou botar Fabrício Veronese.com aqui no caso é aqui é o color né que eu acho que acabei apagando aqui e aí eu coloco aqui o Fabrício Veronese e eu vou fazer o seguinte tá eu vou pegar esse cara aqui eu vou botar aqui domínio Fabrício, tá? E eu vou pegar esse mesmo cara aqui, eu vou copiar tá?

**[04:30]** Vou colar e aqui eu vou botar o nome dele lá de Fabrício ao invés de Fabrício aqui eu vou botar Nip e a gente vai fazer aqui também com Nip.io eu vou pegar aqui o meu IP do Ingress Controller. mctl get svc menos n ingress-endnex E a gente vai pegar aqui o meu IP. E vamos fazer aqui um teste primeiro. Vou botar aqui o meu ip e vamos fazer um teste primeiro botar aqui o ip aqui ó o ip.nip.io opa tem dois pontos aqui fiz uma besteirinha não tem problema coloco aqui vamos ver a lá tá por engenharia ok então vamos botar aqui também onde está a fabrício veronese agora eu vou botar aqui o ip mais um único ponto aí o beleza vou colocar aqui vou colocar aqui e vou colocar cadê eu fiz besteira fiz besteira não aqui tá o Fabrício e aqui tá o nip não então beleza eu copiei lá e coloquei aqui beleza que tal domínio show de bola então vamos Vamos agora rodar esse cara, kubectl apply-f deployment.yml.

**[06:07]** Aplico aqui, ele vai criar. Se eu vir aqui, no caso eu só fiz o deployment, agora vou executar aqui o kubectl apply-f ingress. Ele vai criar aqui três ingress. O default e o dos domínios aqui. Então, se eu vir aqui, cubctl get ingress, vamos ver. Aqui, ó, ele tem tanto o registro default, né, o default backend, aqui o com os domínios Fabrício e aqui o nip.io, certo? Então, beleza, é exatamente isso que eu quero. Deu uma zoada aqui, né, na... Ah, agora sim, ficou bem melhor certo então beleza é exatamente isso que eu quero de uma zoada aqui né na agora sim ficou bem melhor né está aqui agora é com os três registros certo e agora eu vou fazer o seguinte vou testar esse cara e será que eu fiz besteira aqui deixou aplicar aqui de novo pra ver se foi isso. Uai, aqui deu ruim.

**[07:05]** Deixa eu aplicar aqui para ver se teve alteração. Acho que não, beleza. Então, agora vamos testar esse cara. Primeiro, vamos testar aqui com o IP. Se eu rodar, ele vai para o Nginx, que é o default. Agora, se eu pegar aqui o blue.ip, ele vai para o blue. E também fazendo o load balance. Balanceamento, bonitinho, batendo lá no service internamente, tendo lá o meu service como cluster IP. Se a gente ver aqui, kubectl, getService, está aqui, tudo cluster IP. Não estou gastando dinheiro com IP público,o, só o IP do Ingress Controller Certo? E aqui, cadê? Botando aqui o green também Cadê?

**[07:54]** O green aqui também A lá, mesma coisa Botar aqui o color Ele vai para o Nginx Porque eu não botei a regra de path Opa Color.nip.io ele vai para o Nginx porque eu não botei a regra de path opa color.nip.io opa color opa, deixa eu pegar aqui o IP cadê o IP aqui, tá aqui né esse carinha aqui .nip.io ah, beleza aqui no caso, se eu botar o color Ele vai dar ruim Porque Eu não coloquei lá o meu path Então ele não vai encontrar aqui o caminho Porque eu não tenho um path lá E se eu colocar aqui o blue Olha lá, beleza Blue Aqui eu vou botar o green Ele vai dar o green Ele vai pro green aqui E eu também posso trocar aqui Ao invés de colocar dessa forma Com o nip.io Eu posso botar Fabrício Veronese.com Olha lá, ele vai ter O mesmo comportamento Se eu botar aqui blue A mesma coisa Se eu tirar aqui o blue E colocar aqui no subdomínio vai ter aqui ó mesmo comportamento então agora você sabe como utilizar o enginex ingress controller para acessar as suas aplicações dentro do k de forma externa, utilizando o domínio ao invés de utilizar IP, e também você está economizando endereço IP no seu Cloud Provider, porque você não vai precisar criar todos os seus serviços como Kubernetes.

---

← [Ingress Baseado em domínio](../m12-ingress-controller/dp06-m12-a09-ingress-baseado-em-dominio.md) · [Introdução](../m13-ciclo-de-vida-do-pod/dp06-m13-a01-introducao.md) →
