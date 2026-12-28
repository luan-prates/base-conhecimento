---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Parametrizações da camada de Infra"
aula: 4
titulo: "Inversão de dependência no laravel"
duracao: "04:44"
status: transcrita
conteudo_id: 8821
video_id: "43c111ee-3f7b-48a6-86b5-64dd58709ec3"
temas: []
---

# Inversão de dependência no laravel

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Parametrizações da camada de Infra](f338-m27-parametrizacoes-da-camada-de-infra.md)

← [Criando um service provider personalizado](../m27-parametrizacoes-da-camada-de-infra/f338-m27-a03-criando-um-service-provider-personalizado.md) · [Parametrizando a dinâmica de eventos do domínio](../m27-parametrizacoes-da-camada-de-infra/f338-m27-a05-parametrizando-a-dinamica-de-eventos-do-dominio.md) →

## Transcrição

**[00:00]** então agora o que a gente pode fazer? já fazer aquela inversão de dependência ou seja, onde está implementando os 3D, onde injetou a interface X não quero que eu utilize a interface X, mas sim a classe concreta Y então a gente investe as dependências aqui agora então qual que ainda falta? se aplica o nosso base, videos e case temos aqui o nosso repositório, que a gente ainda não fez a nossa inversão de dependência ou seja, não fez o bind deles, então vamos fazer desse cara vou copiar aqui do nosso Client Access Provided, onde estão ficando os nossos binds agora e aqui em Register vou duplicar essa linha vou usar um singleton, no mesmo caso pode ser um singleton vou pegar o nosso Video Repository Interface então Video Repository Interface e eu vou injetar então o nosso Video Eloquent Repository confirma aqui assim, se importou certinho importou certinho, maravilha a gente já fez a inversão de dependência aqui dos nossos, vou deixar aqui bem comentado repositórios e aqui eu posso desegregar também por exemplo, posso quebrar esse aqui para um método, vou criar um método aqui em Private Function chamado BindRepositories e ele faz isso e aqui então simplesmente chama o nosso BindRepositories e se eu tivesse várias Transactions ou várias outras ações, poderia se agregar também outros métodos qual que é o próximo que a gente tem?

**[01:41]** agora nós temos aqui o nosso FileStorage vamos fazer o bind dele, também pode ser com singleton então a gente passa a nossa class abstrata e a nossa FileStorage se importou certinho aqui beleza? e onde já está o nosso FileStorage interface a gente pode então utilizar aqui o nosso FileStorage que a gente criou que ficou dentro de dentro do Service aqui está ok aqui importou certinho também se eu importar o Service assim a gente pode ter vários serviços que eu vou importar aqui nesse caso maravilha e o próximo que a gente vai fazer então a nossa inversão de dependência é justamente o nosso Event Manager no caso desse aqui não precisa porque ele é basicamente esse cara que basicamente a gente só utiliza, implementa ele mas eu posso, não só posso, como eu vou utilizar ele aqui na verdade, eu vou utilizar o Dispatch dele na classe concreta então eu preciso sim fazer a inversão de dependência vamos fazer para ele também

**[03:22]** pode ser com singleton também aqui eu fiz o bind, é singleton então diz happy singleton aqui eu pego o nosso VideoEventManager interface importa ele aqui e a gente vai utilizar justamente aquele VideoCreated VideoCreatedEvent deixa eu ver se é esse cara aqui mesmo não devia ter colocado o sufixo created ficaria melhor embora está dentro do diretório event mas eu particularmente preferi esse aqui coloquei o sufixo event coloquei aqui agora tem que corrigir aqui ali onde estava importando corrigi feito tudo certo acredito que a gente fez agora todas as nossas inversões de dependências bota aqui de novo os testes para ver se não quebrou nada e tudo em paz

---

← [Criando um service provider personalizado](../m27-parametrizacoes-da-camada-de-infra/f338-m27-a03-criando-um-service-provider-personalizado.md) · [Parametrizando a dinâmica de eventos do domínio](../m27-parametrizacoes-da-camada-de-infra/f338-m27-a05-parametrizando-a-dinamica-de-eventos-do-dominio.md) →
