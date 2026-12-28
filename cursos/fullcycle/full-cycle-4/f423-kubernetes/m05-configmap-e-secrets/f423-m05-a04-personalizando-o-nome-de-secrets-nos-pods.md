---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Kubernetes"
modulo: "ConfigMap e Secrets"
aula: 4
titulo: "Personalizando o Nome de Secrets nos PODs"
duracao: "03:36"
status: transcrita
conteudo_id: 17825
video_id: "48a4d4a2-ee0e-44a1-95c4-5414e83c8bdf"
temas: []
---

# Personalizando o Nome de Secrets nos PODs

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Kubernetes](../f423-kubernetes.md) › [ConfigMap e Secrets](f423-m05-configmap-e-secrets.md)

← [Trabalhando com Secrets no K8S](../m05-configmap-e-secrets/f423-m05-a03-trabalhando-com-secrets-no-k8s.md) · [Volumes e Persistência](../m06-volumes-e-persistencia/f423-m06-a01-volumes-e-persistencia.md) →

## Transcrição

**[00:00]** Outro ponto interessante também, a gente tem o nível de personalização das variáveis de ambiente. Que, por exemplo, eu posso vir aqui no nosso deployment e simplesmente injetar aqui inb, por exemplo. Seja qual for. Deixa eu pensar aqui algum. Deixa eu pegar aqui do nosso projeto. AppVersion. Beleza. Então, eu vou pegar aqui. Então, eu estou injetando AppVersion e simplesmente passo o valor puro. Então, está pegando 1.1.1. Beleza. Então, já simplesmente lançou uma release nova. Essa aqui eu vou injetar nessa variável diretamente lá, de forma manual. Sem pegar de um ConfigMap e sem pegar nenhum de uma env, de nenhuma secret. Beleza. Mas, e se eu quiser pegar aqui, injetar uma variável de forma personalizada o nome, seja de um ConfigMap ou de uma secret?

**[00:51]** Como que eu faço isso? É bem simples também. Então aqui no env eu passo o nome. Então, por exemplo, name. Chamar aqui de app env. só pra simplificar mesmo. Aí aqui, onde eu vou pegar ela? Aí eu posso pegar aqui, ó, faço assim, secret key half, olha só como é fácil. Então eu tô pegando lá a nossa referência, nossa secret, passo o nome da nossa secret, já pegou ali, do que que eu vou pegar a nossa secret? A gente tem a nossa secret, que eu tenho de informação nela, deixa eu ver se eu consigo listar ela, eu tenho aqui o nosso password, então eu vou pegar aqui o...

**[01:38]** o username, só pra exemplificar. Beleza? Então eu tô pegando o mesmo valor que tem lá, só que eu tô injetando outra variável. Então eu tô customizando o valor dela. Então eu tô customizando aqui pra app -inv2. Chama até de app -user2. Na verdade a gente chama até db -user2. Pra ficar mais coerente. Beleza? Então tá aqui, eu tô injetando outra variável. Só que dessa vez eu passei uma env. Só que eu customizei o nome dela trazendo lá da nossa secret. Já vai ser o mesmo valor, porém com o nome customizado. Então eu copio aqui o caminho relativo. Vou aplicar esse cara. Copio essa tela. Apply em "-f". Passo nosso arquivo. Opa. Aqui.

**[02:30]** Faltou uma informação bem importante porque eu simplesmente passei o nosso Secret Key Ref. Aqui está certinho. Mas o que faltou? Eu passar o valor. Só que o valor eu não vou passar. Fixo dessa forma. Vou falar CC value. Vai vir de value. Bom de onde vem aí aqui o alinhamento para pegar o nosso secret só isso esse foi nosso erro cliquei pronto então curto satélite pode deixar um pó de novo aqui quase ele tem um tempo ali de início ó esse aqui já acho que já pegou então curto satélite exec -it o nome do nosso pod eu faço um print inf e vai ver que injetou o nosso dbUser2 com o valor da nossa secret. É isso.

**[03:22]** Então a gente consegue customizar não só de uma secret, conforme a gente fez aqui, de uma secret, mas eu poderia pegar também de um ConfigMap. Então ConfigMap key reference. Seria a mesma ideia. Beleza?

---

← [Trabalhando com Secrets no K8S](../m05-configmap-e-secrets/f423-m05-a03-trabalhando-com-secrets-no-k8s.md) · [Volumes e Persistência](../m06-volumes-e-persistencia/f423-m06-a01-volumes-e-persistencia.md) →
