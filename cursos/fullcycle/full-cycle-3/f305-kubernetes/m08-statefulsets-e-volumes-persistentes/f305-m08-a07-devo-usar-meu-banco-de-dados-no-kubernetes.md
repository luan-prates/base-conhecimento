---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Kubernetes"
modulo: "Statefulsets e volumes persistentes"
aula: 7
titulo: "Devo usar meu banco de dados no kubernetes"
duracao: "05:52"
status: transcrita
conteudo_id: 6883
video_id: "46def38a-5459-48c6-b112-d4bd74e5c81e"
temas: []
---

# Devo usar meu banco de dados no kubernetes

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Kubernetes](../f305-kubernetes.md) › [Statefulsets e volumes persistentes](f305-m08-statefulsets-e-volumes-persistentes.md)

← [Criando volumes dinamicamente com statefulset](../m08-statefulsets-e-volumes-persistentes/f305-m08-a06-criando-volumes-dinamicamente-com-statefulset.md) · [Visao geral](../m09-ingress/f305-m09-a01-visao-geral.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? Espero que até agora você tenha gostado do que você viu aqui nesse capítulo, onde a gente falou sobre volumes, a gente falou sobre volumes persistentes, storage class, stateful set e tudo esses tipos de coisa, principalmente quando a gente quer gravar, persistir dados no kubernetes. Agora a grande pergunta que não quer calar, todo mundo faz, é uma discussão muito longa mesmo, é o seguinte, Wesley, você mostrou o exemplo do MySQL por exemplo aqui, mas vale a pena eu guardar, usar o meu banco de dados dentro do kubernetes? É seguro eu fazer isso? É rápido eu fazer isso?

**[00:45]** O que eu devo fazer? Bom pessoal, é o seguinte, em relação à parte de estrutura, dá pra você perceber que o kubernetes, ele tem diversos recursos para te ajudar durante todo esse processo. O grande ponto é que, na minha opinião, eu estou dando a minha opinião, Wesley, que não sou o DBA, mas a minha opinião é a seguinte, quando eu tenho o meu projeto, eu não deixo o meu banco de dados gravado no kubernetes, eu deixo ele fora do kubernetes, eu acho que o kubernetes é uma ferramenta fantástica para aplicações stateless e para aplicações stateful, eu acho que tem muito ainda que amadurecer e eu não acho que é necessariamente culpa do kubernetes, é até mesmo as próprias aplicações amadurecerem, por exemplo, bancos de dados, até que ponto esses caras eles conseguem realmente escalar, como que você vai tunar esse banco de dados, daqueles limites que você precisa quando o gargalo está ali, aquelas métricas, tudo aquela história, banco de dados é algo complexo pra caramba, principalmente se você está rodando aplicação muito crítica, obviamente, você tem um sistema simples, não tem tanta dor de cabeça, acho que não tem problema nenhum você tacar seu banco de dados dentro do kubernetes, rodar e etc, mas uma aplicação crítica, eu acho que o banco de dados é algo tão tunável, é um mundo tão paralelo, que eu Wesley, eu tendo sempre a deixar banco de dados fora do kubernetes, vou dar um exemplo hoje, a estrutura que eu trabalho hoje, eu tenho uma sql, eu trabalho com possibles sql, eu tenho elasticsearch, por exemplo, e todos esses meus bancos de dados não ficam dentro

**[02:25]** do meu cluster kubernetes, eu uso serviços gerenciados que me dão paz de espírito e saber que esses caras vão conseguir gerenciar melhor do que eu gerenciaria, como eu disse pra você, eu também não sou um especialista em banco de dados, eu também não sou dba, então eu confio muito mais em deixar, sei lá, no amazon rds, no google cloud databases, onde eles gerenciam o seu banco de dados, tem todo o processo de multi A a Z, zona de disponibilidade, replicação, backup e tudo mais, que é algo tão crítico, que eu prefiro deixar fora do kubernetes, eu conheço pessoas que trabalham com banco de dados dentro do kubernetes e está tudo ok, eu já trabalhei com bancos de dados no kubernetes, nunca tive o problema, mas eu assumo pra você que eu nunca tive uma aplicação extremamente crítica que eu precisasse, que eu coloquei no kubernetes e além disso, se fosse tunar essa aplicação ia dar um super mais trabalho, então a minha recomendação, Wesley, pessoal, tem gente que pode concordar, não concordar, é, não trabalhe com seu banco de dados, principalmente se for algo muito crítico rodando dentro do kubernetes, pegue um serviço gerenciado ou gerencie você mesmo seu banco de dados, se você for um cara bom de banco de dados, mas eu tendo a deixar isso de lado, isso não significa que você não pode ter algumas aplicações, sei lá, um wordpress no seu kubernetes, que você possa rodar o banco de dados, deixando no kubernetes e também o upload de arquivos, aquela pasta onde você cria um volume persistente lá no wp-data, wp-content, pra você

**[04:10]** colocar ali, vai funcionar numa boa galera, então essa que é a minha dica, meu ponto de reflexão, obviamente que essa minha opinião pode mudar conforme o tempo for passando, conforme o kubernetes for amadurecendo, o stateful set do kubernetes amadureceu muito também, mas eu acho que não há questão nem muito do kubernetes, eu acho que banco de dados é algo muito crítico pra misturar um pouco as bolas ali dentro do kubernetes, fora que tem os pontos de latência de rede, de disco e tudo mais, mas de qualquer forma eu tendo a deixar fora, isso não significa que você tem que deixar fora, mas saiba que eu, Wesley, a postura que eu adoto hoje, meus bancos de dados não rodam no kubernetes, stateful set que eu rodo normalmente é, volume persistente, guardar set, coisas desse tipo, mas nada também de muita, com muita diferença e etc. Maravilha?

**[05:11]** Pessoal, eu realmente espero que você tenha gostado desse módulo, ele é um módulo bem importante, todo mundo precisa gravar dados, todo mundo precisa persistir dados, stateful set de uma forma ou de outra é um recurso muito utilizado, espero que você utilize com muita sabedoria, tome cuidado porque dados são dados, tem que garantir que aqueles discos que ele gera na sua cloud, eles estão sendo feitos backups também, pra você não perder os dados de um dia para o outro, sair chorando aí, tá bom? Um grande abraço pra vocês e até o nosso próximo vídeo.

---

← [Criando volumes dinamicamente com statefulset](../m08-statefulsets-e-volumes-persistentes/f305-m08-a06-criando-volumes-dinamicamente-com-statefulset.md) · [Visao geral](../m09-ingress/f305-m09-a01-visao-geral.md) →
