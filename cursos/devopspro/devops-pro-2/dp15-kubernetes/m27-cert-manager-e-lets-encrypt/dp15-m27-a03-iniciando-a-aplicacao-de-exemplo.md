---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes"
modulo: "Cert-Manager e Let’s Encrypt"
aula: 3
titulo: "Iniciando a Aplicação de Exemplo"
duracao: "02:26"
status: transcrita
conteudo_id: 204
video_id: "807e9ae4-4840-476a-8401-512e10f61649"
temas: []
---

# Iniciando a Aplicação de Exemplo

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes](../dp15-kubernetes.md) › [Cert-Manager e Let’s Encrypt](dp15-m27-cert-manager-e-lets-encrypt.md)

← [Instalação](../m27-cert-manager-e-lets-encrypt/dp15-m27-a02-instalacao.md) · [Criando os Issuers de Homologação e Produção](../m27-cert-manager-e-lets-encrypt/dp15-m27-a04-criando-os-issuers-de-homologacao-e-producao.md) →

## Transcrição

**[00:00]** Para a gente começar a utilizar o Cert Manager, eu vou criar aqui um ambiente inicial. E eu vou utilizar lá o mesmo exemplo que eu utilizei quando estava falando com vocês sobre o Traffic. Vai ser um Nginx com um Service e eu vou criar aquele Ingress Route que fizemos também lá na aula de Traffic. Então, eu já tenho aqui os Iemos, que aqui no caso estou utilizando o nginx, container também o nginx, aqui eu não vou colocar o resource, não vou colocar nada disso, é bem demonstrativo mesmo, eu vou deixar esse alerta aqui, não tem problema, e aqui o service, eu vou aplicar esse cara, ctrl apply, menos f, clicar em ctrl apply-f app-exemplo aí já criou ctrl getall tá lá ó criando tudo eu tô utilizando o service do tipo cluster ip porque eu não vou expor ele externamente quem vai expor quem vai ficar exposto é o ingress controller beleza agora que eu tenho ingress route igualzinho na da aula de traffic eu tenho aqui ó simple ingress route tem aqui o host veronese net rule enginex service aqui eu também tenho CTL, GetAll, o mesmo ambiente que eu fiz lá com vocês na aula de Traffic, mesma instalação, igualzinho, se tiver com dúvida é só verificar lá na aula de Traffic. Aqui, tudo rodando de boa.

**[01:45]** Já botei aqui o External IP lá na minha resolução de domínio, meu DNF. E agora eu vou aplicar aqui o Ingress Route. Cube CTL, Apply, menos F, Ingress Route. Apliquei. E agora eu vou testar esse cara, vou abrir aqui no browser, vou abrir uma aba anônima aqui para não ter nada guardado beleza, funcionando de boa, já está funcionando aqui o meu Nginx então agora eu posso partir para a criação dos meus issues, dos meus certificados com o SetManager

---

← [Instalação](../m27-cert-manager-e-lets-encrypt/dp15-m27-a02-instalacao.md) · [Criando os Issuers de Homologação e Produção](../m27-cert-manager-e-lets-encrypt/dp15-m27-a04-criando-os-issuers-de-homologacao-e-producao.md) →
