---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Jenkins"
modulo: "Módulo Jenkins"
aula: 4
titulo: "Configurando as Credenciais"
duracao: "02:49"
status: transcrita
conteudo_id: 210
video_id: "5e13bfec-7422-4c2a-b81d-1bb8d56dd0e7"
temas: []
---

# Configurando as Credenciais

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Jenkins](../dp08-jenkins.md) › [Módulo Jenkins](dp08-m01-modulo-jenkins.md)

← [Instalando os plugins](../m01-modulo-jenkins/dp08-m01-a03-instalando-os-plugins.md) · [Conectando ao Kubernetes](../m01-modulo-jenkins/dp08-m01-a05-conectando-ao-kubernetes.md) →

## Transcrição

**[00:00]** Agora eu preciso criar credenciais no Jenkins. As credenciais são criadas para eu utilizar no processo de CICD autenticações, só que sem colocar ali hardcode no meu processo de pipeline as minhas senhas, que são dados sensíveis. Então no Jenkins eu tenho o recurso de credencial. Aqui no caso eu vou utilizar três credenciais. Eu vou utilizar as credenciais do meu Docker Hub, que eu vou precisar quando for fazer o push da minha imagem Docker para o meu repositório. Vou criar aqui também duas credenciais para o Kubernetes, que vai ser o kubiconfig e o keys do kubiconfig. E para fazer isso eu venho em gerenciar Jenkins manage credentials e aqui eu vou adicionar vem aqui no domains addcredentials e vou colocar aqui justamente as minhas credenciais no caso do docker vai ser username with password, porque é usuário e senha.

**[01:06]** E vou colocar aqui minhas credenciais. No caso vai ser Fabrício Veronese. A senha, vou colocar aqui a minha senha. E o ID eu vou colocar dockerhub. A descrição também vai ser docker hub ok então aqui eu criei a minha credencial do docker hub vou adicionar mais credencial no caso do secret file eu mudo aqui ó para secret file vou colocar global escolho meu arquivo, no caso eu vou pegar aqui o arquivo config do meu kubectl que já tem o kubernetes que eu vou utilizar, coloco aqui beleza, vou colocar aqui kub, a description também vai ser kub, dou um ok, tá criado aqui também o meu secret file do kubiconfig e agora eu vou colocar mais uma credencial que vai ser o meu kubiconfig para isso eu venho aqui ó kubernetes configuration global também o id vai ser kubiconfig description também e aqui eu vou pegar o conteúdo do meu kubiconfig e vou colocar direto aqui nessa caixinha content. Vou só pegar aqui o conteúdo certo, no ok, beleza então são essas credenciais que eu tenho que criar

---

← [Instalando os plugins](../m01-modulo-jenkins/dp08-m01-a03-instalando-os-plugins.md) · [Conectando ao Kubernetes](../m01-modulo-jenkins/dp08-m01-a05-conectando-ao-kubernetes.md) →
