---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes 2.0 - Aplicações"
modulo: "Segurança"
aula: 10
titulo: "Service Account - Criação do Secret"
duracao: "04:04"
status: transcrita
conteudo_id: 861
video_id: "642c77ee-ace3-4c34-aa84-4887214e19df"
temas: []
---

# Service Account - Criação do Secret

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes 2.0 - Aplicações](../dp06-kubernetes-2-0-aplicacoes.md) › [Segurança](dp06-m17-seguranca.md)

← [Service Account - Prática](../m17-seguranca/dp06-m17-a09-service-account-pratica.md) · [Service Account - Autenticação para o Container Registry](../m17-seguranca/dp06-m17-a11-service-account-autenticacao-para-o-container.md) →

## Transcrição

**[00:00]** Bom, agora outro ponto muito importante aqui em relação ao service account. Anteriormente, algumas versões anteriores do Kubernetes, o service account, além de ser persistido dentro do seu pod, montando ali dentro do seu pod como um volume, ele também era acessível aqui via secret. Se eu executasse aqui Kubectl GetSecret, ele aparecia aqui por padrão, todas as chaves, tanto o certificado do Cluster Kubernetes, quanto o nome do Namespace e também o token, eles apareciam aqui por padrão mas hoje isso não acontece mais por uma questão também de segurança, mas pode acontecer de você precisar deles para, novamente, fazer uma aplicação que interaja com o cluster Kubernetes, que precise ali dos dados do SESC Account, você pode precisar desse cara.

**[00:56]** E aí você pode precisar acessar ele via Secret. Então tem uma forma de você fazer a criação desse Secret, caso você precise então eu quero te mostrar aqui pra você ver como fazer pra fazer isso você vai ter que criar um secret então junto aqui com o manifesto eu posso vir aqui tá e fazer aqui a criação mesmo do meu ciclo de que a perversão botar aqui é de um opa é possível não aqui no caso é ver um certo depois eu vou botar aqui o carne colocando aqui o objeto que vai ser o ciclo e opa botar aqui ó o meu ciclo e botar aqui o meta data certo colocando aqui o name que eu vou botar web secret certo depois botar aqui o spec aqui no caso não vai precisar do spec mas eu vou adicionar aqui o annotations né botar aqui duas annotations ou melhor vou botar aqui uma anotation especificando aqui o seguinte é que eu vou utilizar esse secret ele vai ser utilizado para pegar a informação do service account então vou colocar aqui kubernetes.io barra service account opa service account traço account ponto name e aí eu vou colocar aqui o nome do meu secret que vai ser web que é o melhor do service account que eu vou utilizar que vai ser

**[02:37]** o web e aí aqui ao invés de utilizar o spec eu vou que não tem né no eu vou colocar aqui o o tipo de que eu vou utilizar que vai ser o que vai ser o Kubernetes opa Kubernetes ponto IO barra service account token certo dessa forma aqui e aí, se eu executar de novo kubectl apply-f deployment, aqui ó, ele vai criar pra mim, e se eu vir aqui kubectl get secret eu vou ter aqui ó, meu secret criado, e se eu vir aqui, kubectl describe describe secret botão aqui Web secret Eu vou ter aqui Exatamente o certificado O namespace e o token Lembrando que eles estão aqui em base 64 Você vai ter que fazer o decrypt Mas você consegue pegar As informações aqui também Do service account Todas as informações de autenticação e agora a gente vai ver como utilizar aqui também o service account para vincular as nossas credenciais do repositório docker no repositório de containers caso a gente esteja trabalhando com repositórios privados

---

← [Service Account - Prática](../m17-seguranca/dp06-m17-a09-service-account-pratica.md) · [Service Account - Autenticação para o Container Registry](../m17-seguranca/dp06-m17-a11-service-account-autenticacao-para-o-container.md) →
