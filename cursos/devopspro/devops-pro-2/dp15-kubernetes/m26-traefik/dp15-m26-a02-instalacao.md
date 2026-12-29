---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes"
modulo: "Traefik"
aula: 2
titulo: "Instalação"
duracao: "03:13"
status: transcrita
conteudo_id: 197
video_id: "d33517a1-4346-4183-ac17-25f39f1cdca4"
temas: []
---

# Instalação

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes](../dp15-kubernetes.md) › [Traefik](dp15-m26-traefik.md)

← [Introdução](../m26-traefik/dp15-m26-a01-introducao.md) · [Criando a Aplicação de Exemplo](../m26-traefik/dp15-m26-a03-criando-a-aplicacao-de-exemplo.md) →

## Transcrição

**[00:00]** Antes de configurar a rota, eu tenho que ter uma aplicação de exemplo, eu tenho que ter uma aplicação para poder criar uma rota e ele acessar. Então, eu vou criar aqui um Nginx simples, fazer um deployment com um pod utilizando o Nginx e criar um service aqui do tipo Cluster IP, que é o interno, que é utilizado internamente no Cluster, como a gente já viu, para servir de exemplo. Então, vamos lá. Aqui nada muito diferente do que a gente já não fez no curso. Criar aqui um arquivo deployment. Vou criar aqui o kind para aproveitar o autocomplete. Vamos ver aqui. O uma app eu boto enginex opa enginex certo altera aqui a imagem também para utilizar opa vou colar aqui o enginex também na imagem aqui eu vou manter vou só diminuir aqui para não tomar algum problema por quantidade de recurso deixa eu ver vou botar aqui 200 e a porta aqui vai ser a 80 mesmo salvo aqui o arquivo e agora eu vou criar um service para esse cara opa para nginx service, o select eu vou copiar aqui a mesma coisa, vou botar o nginx,

**[01:52]** port 80, target port 80 também, beleza, então é isso aqui, executo, kubectl apply f bota aqui o meu service deixa aí ficar pronto aqui estiver rodando agora já está rodando deixa eu pegar aqui e testar com port forward, substr port forward service 8080 direcionou, vamos abrir um browser localhost 8080, tá lá, então meu Nginx já tá rodando e eu posso partir para a configuração da minha rota com o traffic

---

← [Introdução](../m26-traefik/dp15-m26-a01-introducao.md) · [Criando a Aplicação de Exemplo](../m26-traefik/dp15-m26-a03-criando-a-aplicacao-de-exemplo.md) →
