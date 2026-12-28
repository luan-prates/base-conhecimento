---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Kubernetes"
modulo: "ConfigMap e Secrets"
aula: 3
titulo: "Trabalhando com Secrets no K8S"
duracao: "06:28"
status: transcrita
conteudo_id: 17824
video_id: "c50d9666-da37-45da-a22c-98a710e6c1f3"
temas: []
---

# Trabalhando com Secrets no K8S

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Kubernetes](../f423-kubernetes.md) › [ConfigMap e Secrets](f423-m05-configmap-e-secrets.md)

← [Montando Arquivos de ConfigMap nos Pods](../m05-configmap-e-secrets/f423-m05-a02-montando-arquivos-de-configmap-nos-pods.md) · [Personalizando o Nome de Secrets nos PODs](../m05-configmap-e-secrets/f423-m05-a04-personalizando-o-nome-de-secrets-nos-pods.md) →

## Transcrição

**[00:00]** Agora é hora da gente trabalhar com informações sensíveis. Então, por exemplo, se eu tenho um token JWT, se eu tenho uma secret que eu vou utilizar para, principalmente, criar o nosso token JWT, ou entre os tokens, tokens de APIs, ou se eu tenho informações sensíveis, como informações de senha, de banco de dados. Então, onde eu armazeno isso? Eu armazeno isso em uma secret. Então, eu poderia criar um arquivo aqui de secret, e com muito cuidado, obviamente, para não versionar ele. Ou eu posso criar ele via CLI. Que é o que eu vou fazer aqui para simplificar o nosso processo. E depois eu mostro como esse arquivo ficou. Então o comando é. kubectl. kubectl. create. Secret. Então nesse caso não é um config map. Agora é um secret. generic. E aqui o nome da nossa secret. Por exemplo, app-fc.

**[00:53]** Secret. Beleza. Poderia colocar tudo na mesma linha. Mas como eu vou colocar na linha de baixo, você coloca esse aqui para continuar o comando embaixo. Vou dar um tab aqui para ficar melhor a orientação. E aqui a gente passa um --from-literal. Por que esse --from-literal? Se eu não passar esse --from-literal, eu preciso converter este valor. Ou seja, o valor de cada secret é um base64. Mas se eu simplesmente coloco o --from-literal, no momento que ele cria a nossa secret, ele automaticamente consegue converter o valor que eu colocar em texto puro aqui, em plain text, justamente para o valor base64. O que facilita bastante o nosso trabalho. Então vamos passar para lá, por exemplo, db-user, com o nome de, por exemplo, root.

**[01:42]** Você não vai conectar, obviamente, com root, chamando aqui de db-user. E eu vou repetir isso daqui. Vou colocar a variável ali de baixo, coloco essa aqui. E aqui eu coloco o nosso db-password. Aqui eu passo a senha do banco. Veja que eu estou passando em plain text, texto puro. Obviamente, se eu quisesse criar outras variáveis sensíveis, bastaria ir incluindo aqui. Copiar esse comando. Vou vir aqui e vou criar esse cara. Opa, ele errou aqui. Ops, até ele. create secret. Deixa eu ver onde eu errei aqui. Ah, aqui eu coloquei literal, é --from-literal. Agora sim.

**[02:39]** Opa, criou. Ops, até ele. get secret. Aí é que eu vejo nossas secrets. Temos apenas uma, com dois dados aqui, se eu quiser ver o conteúdo dela, veja como é simples, kubectl get secret, o nome da nossa secret, e aqui eu passo o formato, então, --output, e eu quero ver no formato YAML. Veja que é bem simples, se eu fosse criar manualmente, apiVersion: v1, no data eu passaria todas as informações, o kind do tipo secret, no metadata eu simplesmente colocaria o nome, e se eu quisesse também o namespace default. Então só isso. Essas outras informações aqui ele injetou automaticamente. Beleza? Então veja que ele já colocou aqui em base64. Se eu quiser ver essa informação, tem vários sites aí de decode. Mas aqui eu consigo, por exemplo, isso aqui. Deixa eu ver se eu consigo aqui. Pega esse valor.

**[03:30]** E vou jogar aqui com pipe base64 --decode. Deixa eu ver se é esse mesmo comando. Olha só. Aqui deu certo. Então veja que... Eu não poderia salvar esse valor em texto puro aqui, porque o nosso secret daria erro. Agora, como a gente criou o isRelay, então ele já fez isso automaticamente. Então, eu coloco aqui os valores 1, base e 64. Beleza? E agora, então, como que eu utilizo essa nossa secret lá no nosso deployment? Bem fácil. A gente já tem aqui o caminho das pedras. Então, está aqui o nosso env from. Eu simplesmente viria aqui e colocaria secret half e o nome da nossa secret. O que é isso daqui? Só isso e nada mais. Qualquer que seja o caminho relativo, o kubectl apply --filename com 8s, deixando aplicar a Tá querendo aplicar nosso conflito aqui, mas enfim, aplicou todos ali. Veja que alterou que nós é plain e perfeito nossa curta até ele get pods e tá aqui recriando as fotos aqui.

**[04:48]** Vou pegar um que já tá pronto, esse daqui ó, curta até ele é Zé que "-it", pego o nosso pod, e aqui eu faço simplesmente um printenv. Vai ver que agora ele injetou lá as nossas variáveis de ambiente. Aqui, obviamente, ele injeta o valor em texto puro, porque esse aqui é o que você vai realmente utilizar. A não ser que você tivesse algum acordo com a aplicação, onde você passaria esse valor criptografado, talvez no tipo de criptografia interna, mas enfim, se esse valor está aqui dentro, se alguém conseguir acessar esse pod, de qualquer forma, está vulnerável. A não ser que você tivesse uma engenharia de criptografia muito avançada. Enfim, então aqui a gente conseguiu injetar as variáveis do nosso secret disk aqui. Então todas as secrets que tiver lá naquela secret, automaticamente estão aqui.

**[05:35]** Se eventualmente eu precisar editar uma secret, posso editar ela aqui normalmente. Então, kubectl edit secret, edita a nossa secret. Então, kubectl edit secret, passa aqui o nome da nossa secret. E eu conseguiria editar o arquivo em yaml. Lembrando que aqui, cadê o nosso arquivo? É este daqui. Então está aqui. Aí eu precisaria editar ele para começar a inserir. Aqui eu precisaria editar o valor. Em base64. Não vou editar nada. Ask. Dois pontos. Ok. Isso aí. Beleza? Veja que eu não fiz nenhuma alteração. Mas se eu tivesse feito, ele aplicaria. Aí eu precisaria reiniciar o nosso deployment ali, para ele pegar, reler essas variáveis de ambiente, que eu terei no nosso secret.

---

← [Montando Arquivos de ConfigMap nos Pods](../m05-configmap-e-secrets/f423-m05-a02-montando-arquivos-de-configmap-nos-pods.md) · [Personalizando o Nome de Secrets nos PODs](../m05-configmap-e-secrets/f423-m05-a04-personalizando-o-nome-de-secrets-nos-pods.md) →
