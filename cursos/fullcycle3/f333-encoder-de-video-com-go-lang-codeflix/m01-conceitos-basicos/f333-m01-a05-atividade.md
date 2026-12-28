---
tipo: material
curso: "Full Cycle 3.0"
disciplina: "Encoder de Vídeo com Go Lang - Codeflix"
modulo: "Conceitos básicos"
aula: 5
titulo: "Atividade"
duracao: ""
status: material
conteudo_id: 6001
video_id: ""
temas: []
---

# Atividade

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Encoder de Vídeo com Go Lang - Codeflix](../f333-encoder-de-video-com-go-lang-codeflix.md) › [Conceitos básicos](f333-m01-conceitos-basicos.md)

← [Trabalhando Com Workers](../m01-conceitos-basicos/f333-m01-a04-trabalhando-com-workers.md) · [Repositório git do projeto](../m02-repositorio/f333-m02-a01-repositorio-git-do-projeto.md) →

## Conteúdo do material

Questionário da plataforma: só perguntas e alternativas, sem gabarito.

**1. Qual a diferença entre concorrência e paralelismo?**

- Tarefas paralelas significam que o sistema operacional irá realizar um gerenciamento em paralelo, mas não necessariamente serão executadas simultaneamente. Já tarefas concorrentes significam que o sistema operacional executa primeiramente as tarefas mais leves e depois as mais pesadas.
- Tarefas paralelas ocorrem quando não há risco de race conditions, já tarefas concorrentes é quando há risco de race conditions.
- Tarefas paralelas são tarefas apenas cooperativas, já tarefas concorrentes podem ser cooperativas ou preemptivas.
- Quando tarefas estão rodando em paralelo significa que realmente elas estão sendo executadas simultaneamente (por diferentes núcleos computacionais), já tarefas concorrentes significam que cada parte de uma tarefa é executada enquanto a outra aguarda.

**2. No contexto de multitarefa cooperativa, podemos afirmar que:**

- Que o processo que está sendo executado é gerenciado por um "scheduler" que determina até quando ele poderá ser manter em execução.
- Que o processo que está sendo executado pode se manter em execução impedindo que outro processo seja iniciado.

**3. No contexto de multitarefa preemptiva, podemos afirmar que:**

- Que o processo que está sendo executado é gerenciado por um "scheduler" que determina até quando ele poderá ser manter em execução.
- Que o processo que está sendo executado pode se manter em execução impedindo que outro processo seja iniciado.

**4. O que acontece quando uma thread deixa de ser executada dando espaço a outra?**

- Race condition
- Context switch
- Dead-lock
- Mutex

**5. Race condition acontece quando:**

- Race conditions acontecem quando threads dependem de qualquer estado que esteja compartilhado da aplicação, podendo então gerar resultados inesperados como resultado.
- Quando temos um processador com apenas um núcleo.
- Quando uma thread precisa utilizar mais recurso computacional do que outra

**6. Qual o principal objetivo do "Mutex"?**

- Mutex tem exatamente o mesmo significado de dead-lock
- Mutex ou exclusão mútua significa que diversas threads podem acessar a mesma informação mesmo tempo.
- É uma biblioteca criada na Go Lang que ajuda sistemas a se tornarem multithreads
- Bloquear o estado de alguma informação compartilhada durante sua execução, evitando assim race conditions.

**7. O que é dead-lock?**

- É a situação onde dois ou mais processos ficam impedidos de continuar suas execuções - ou seja, ficam bloqueados, esperando uns pelos outros.
- Dead-lock é quando um processo utiliza o máximo do poder computacional, bloqueando todo o sistema operacional
- É a situação que ocorre quando duas threads acessam a mesma informação sem trabalhar com Mutex.

**8. A linguagem Go Lang é:**

- Considerada interpretada
- Considerada compilada

**9. A linguagem Go utiliza threads reais do sistema operacional para cada go routine?**

- Sim
- Não

**10. Qual o objetivo de um channel na linguagem go?**

- É a forma de definirmos quantos núcleos as go routines poderão utilizar
- Channels ou green threads são threads gerenciadas pela linguagem que ocupam em torno de 2kb.
- Ter acesso a variáveis de ambiente do sistema operacional
- Realizar a comunicação entre go routines
- Channels e Go Routines têm o mesmo significado

---

← [Trabalhando Com Workers](../m01-conceitos-basicos/f333-m01-a04-trabalhando-com-workers.md) · [Repositório git do projeto](../m02-repositorio/f333-m02-a01-repositorio-git-do-projeto.md) →
