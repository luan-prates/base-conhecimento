---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "GitOps com ArgoCD"
modulo: "Estratégias Avançadas de Implantação"
aula: 7
titulo: "Sync Phases and Waves"
duracao: "05:14"
status: transcrita
conteudo_id: 1125
video_id: "19e21ec2-077f-43e8-b6ab-e305856a09e7"
temas: []
---

# Sync Phases and Waves

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [GitOps com ArgoCD](../dp18-gitops-com-argocd.md) › [Estratégias Avançadas de Implantação](dp18-m05-estrategias-avancadas-de-implantacao.md)

← [Sync Windows - Prática](../m05-estrategias-avancadas-de-implantacao/dp18-m05-a06-sync-windows-pratica.md) · [Resource Hooks na Prática](../m05-estrategias-avancadas-de-implantacao/dp18-m05-a08-resource-hooks-na-pratica.md) →

## Transcrição

**[00:00]** Agora vamos falar sobre dois pontos muito importantes aqui quando a gente está fazendo o processo de criação da nossa application e até de atualização da nossa application, da aplicação aqui sendo gerenciada no Argo CD. Eu quero falar com você sobre Sync Phases e Sync Waves. Mas o que é isso? O que quer dizer Sync Phases e Sync Waves? Toda vez que eu estou executando aqui a minha application, fazendo o processo de verificação do repositório Git e aplicar no meu ambiente, eu tenho aqui algumas fases de sincronização. E algumas dessas fases são a pré-sincronização, o pré-sync, onde é uma fase antes de executar a sincronização.

**[00:49]** Então, antes de executar a sincronização do repositório com o meu ambiente, eu tenho esse pré-sync. Eu tenho o sync, que é o processo de sincronização, a fase de sincronização do meu ambiente com o repositório e eu tenho também o post-sync que é depois da sincronização eu tenho essa fase existem outras fases também mas vamos ficar nessas três aqui certo e imagina o seguinte sempre que eu for começar a fazer uma sincronização ou quando eu tiver fazendo uma sincronização ou terminando a sincronização, eu quero interceptar essas fases e fazer ali um disparar um evento, notificar alguém de que olha, começou a sincronização da aplicação de carrinho de compras ou de listagem de produtos e por aí vai.

**[01:45]** Notificar a equipe responsável, avisar quando está o processo de sincronização ou avisar que deu erro na sincronização. Falar, olha, acabou a sincronização e deu problema na sincronização. Vai lá ver o que está acontecendo. Eu quero interceptar essas fases para poder manipular com certos eventos. Eu consigo fazer isso utilizando hooks. Então, sync phases são essas fases de sincronização. E caso eu queira interceptar essas sincronizações para gerar uma notificação ou fazer qualquer outra etapa do meu ciclo, eu posso fazer isso utilizando o Sync Face. Um ótimo exemplo disso também, digamos que eu estou trabalhando aqui com uma aplicação e essa aplicação tem alteração no banco de dados.

**[02:37]** E meu banco de dados não é feito deploy aqui junto na aplicação. Eu estou rodando esse cara num RDS lá na nuvem ou algo do tipo antes de sincronizar a aplicação, eu tenho que executar os scripts de alteração de migration, eu posso colocar isso no hook de pré-sync e por aí vai a ideia é você entender essas fases, o pré-sync, o sync e o pós-sync e entender que você pode interceptar esses eventos você pode disparar eventos utilizando o Hulk certo agora isso e são são os cinco fezes eu tenho também os cinco waves o que que rola quando eu tô aqui atualizando meus componentes estou fazendo a sincronização dos meus componentes eu não tenho um controle exato sobre a ordem é dessas sincronizações ou seja a ordem em que os objetos aqui eles vão ser criados e pode ser que seja necessário você ter um controle sobre isso você tem um controle sobre as ondas de sincronização desses elementos que fazem parte da application isso é uma sincwave por padrão você tem ali uma ordem pré-definida do ArgoCd na implementação do ArgoCd onde você tem aqui alguns critérios. A primeira regra padrão dele é que ele tem uma lista aqui de sincronização de componentes.

**[04:09]** Eu vou mostrar aqui para você. Deixa eu colar aqui. No próprio código do GitHub, do Argo CD, eu tenho aqui a sincronização que ele faz. Essa é a ordem de sincronização. E eu tenho também uma outra regra de sincronização baseada no nome. Essas são as regras default. Quando você não coloca nada, ele vai seguir essa ordem e também o nome dos componentes. Mas não é isso que eu quero. Eu quero ter um controle, é aí Phase e o Sync Wave Começando com o Sync Phase que é a criação de hooks para interceptar esses eventos

---

← [Sync Windows - Prática](../m05-estrategias-avancadas-de-implantacao/dp18-m05-a06-sync-windows-pratica.md) · [Resource Hooks na Prática](../m05-estrategias-avancadas-de-implantacao/dp18-m05-a08-resource-hooks-na-pratica.md) →
