---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes 2.0 - Aplicações"
modulo: "Gerenciamento de Configuração"
aula: 6
titulo: "ConfigMap - Definindo por referência"
duracao: "04:11"
status: transcrita
conteudo_id: 680
video_id: "8130f3d6-831a-43b3-ad17-2f4f3939f33b"
temas: []
---

# ConfigMap - Definindo por referência

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes 2.0 - Aplicações](../dp06-kubernetes-2-0-aplicacoes.md) › [Gerenciamento de Configuração](dp06-m06-gerenciamento-de-configuracao.md)

← [ConfigMap - Criação](../m06-gerenciamento-de-configuracao/dp06-m06-a05-configmap-criacao.md) · [ConfigMap - Definindo por valor](../m06-gerenciamento-de-configuracao/dp06-m06-a07-configmap-definindo-por-valor.md) →

## Transcrição

**[00:00]** Bom, então vamos lá. Vamos aqui configurar agora a nossa aplicação para rodar aqui com as configurações desse ConfigMap que a gente acabou de criar, certo? Como eu disse, tem duas formas de fazer essa configuração. Configurar por referência ou configurar por valor. configurar por valor agora eu vou te mostrar como fazer isso por referência ou seja eu referenciar o config map aqui nesse pode para ele utilizar e configurar a aplicação para fazer dessa forma para utilizar o config map por referência é importante seguinte todos os elementos chave valor né todos esses parâmetros que eu vou utilizar eles precisam tá com o mesmo nome ou seja tem que bater aqui o nome da chave aqui dos config maps para ele pegar aqui o valor e utilizar dentro do pódio então por exemplo aqui ó app name tá aqui ó igualzinho app name app version app version app autor mesma coisa autor tá aqui batendo também então com esse config map aqui eu consigo utilizar sem problema nenhum porque todos eles são iguais se tiver diferente você vai ter que utilizar por valor que você vai ver em seguida certo bom para fazer a configuração aqui por referência referenciais e config map aqui no meu pode é muito fácil é só tirar aqui o env certo eu vou pegar aqui o env e vou tirar e aqui eu vou fazer o seguinte eu vou botar o env from ou seja ele vai pegar os parâmetros de configuração de algum lugar e aí qual vai ser esse lugar vai Vai ser o config map ref.

**[01:47]** É a referência do config map. E aí eu só preciso colocar aqui o nome do config map. E aí ele vai funcionar aqui. App config, coloco aqui. Beleza, ele vai capturar aqui para mim todos os valores do config map. Beleza? Lembrando, eu tenho que estar com todos eles aqui iguaizinhos. Ok? Então agora, kubectl apply-f deployment aplico. Olha lá, ele já pegou a configuração. Kubectl get pod. Está lá, ele tá criando aqui, né, ele acabou de criar, ele tá aqui baixando a imagem, provavelmente tá rodando em um outro nó, mas agora o que vai acontecer?

**[02:36]** Esses parâmetros aqui vão mudar pros valores que tão aqui no config map. No caso, o config map já tá criado aqui, ó, kubectl, get config map no caso o config map já tá criado aqui ó clubectl get config map a gente fez aqui no último vídeo foi com essa configuração aqui certo deixa eu rodar esse cara para ver se ele já tá rodando ela já tá rodando se eu atualizar aqui agora a Laura ele já atualizou para aplicação config map 4.0 Fabrício Veronesa pô se eu quiser sei lá a configuração a criação do config map via comando imperativo também é funcionar da mesma forma certo mas como a config map eu gosto de utilizar aqui o manifesto para criar é claro você pode criar também da forma imperativa, sem problema nenhum, inclusive, aqui no caso eu vou deixar separado, mas você pode pegar aqui e colocar tudo junto aqui no mesmo arquivo de deploy, certo? Então essa aqui é a forma que eu referencio o config map aqui todo, ele vai pegar todo o config map e vai configurar dentro do meu pod então por isso que é importante eu tá com todas as chaves aqui com a mesma chave ali que é preciso para configurar aqui a variável de ambiente no meu pódio então agora vamos ver como fazer a configuração na pegar e a configuração do config map os valores do config map e utilizar só os valores, sem a referência no caso de estar com um carinha aqui com uma chave diferente.

---

← [ConfigMap - Criação](../m06-gerenciamento-de-configuracao/dp06-m06-a05-configmap-criacao.md) · [ConfigMap - Definindo por valor](../m06-gerenciamento-de-configuracao/dp06-m06-a07-configmap-definindo-por-valor.md) →
