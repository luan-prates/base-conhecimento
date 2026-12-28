---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Sistemas monolíticos"
modulo: "Conceitos básicos"
aula: 8
titulo: "E os Microsserviços"
duracao: "03:44"
status: transcrita
conteudo_id: 8375
video_id: "561d4cbf-6266-4006-a340-99ff83c4144c"
temas: []
---

# E os Microsserviços

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Sistemas monolíticos](../f323-sistemas-monoliticos.md) › [Conceitos básicos](f323-m01-conceitos-basicos.md)

← [Segregação de banco de dados](../m01-conceitos-basicos/f323-m01-a07-segregacao-de-banco-de-dados.md) · [Shared Kernel](../m01-conceitos-basicos/f323-m01-a09-shared-kernel.md) →

## Transcrição

**[00:00]** Bom pessoal, o seguinte, no vídeo anterior eu falei sobre a segregação de bancos de dados, a gente falou sobre a separação de módulos e o que talvez deva ter passado um pouquinho aí na sua cabeça é, poxa vida, eu crio contextos, eu separo, eu faço isso, eu faço aquilo, múltiplos bancos de dados, não sei o que, não sei o que, se é pra fazer esse nível de segregação, não é melhor eu já trabalhar com microserviços e ponto? Talvez isso tenha passado pela sua cabeça, porque já passou pela minha também. E a resposta aqui é o seguinte, você vai ter um único deploy, você vai ter uma única operação, você vai estar operando um único sistema, você vai ter a observabilidade, mesmo que você esteja trabalhando com módulos dentro de um único sistema, o seu tracing é muito mais simples, então você vai ter observabilidade simplificada, muitas vezes a própria instrumentação dessa observabilidade, ela já vem pronta por diversos APMs que você apenas adiciona a um cara lá e já era, legal?

**[01:22]** Outra coisa, os sistemas eles vão se comunicar internamente, eles tem APIs, mas elas são internas, elas não tem que acessar o mundo de fora, ter potenciais problemas de latência, de rede. Outra coisa, você vai estar usando sempre a mesma linguagem, nossa Wesley, mas não é ruim? Depende, o copo meio cheio, meio vazio, vou dar um exemplo, se você tiver uma única linguagem, você vai ter menos governança, por quê? Porque um grande desafio para muitas empresas hoje em dia, é que os caras trabalham com micro serviços, e o que acontece? Tem tanta linguagem na empresa, que você acaba tendo inclusive micro serviços órfãos de profissionais, porque quem fez, saiu da empresa, e é uma linguagem, sei lá, exótica, o cara estava, sei lá, fazendo um negócio, um micro serviço em Elixir, um outro em Scala, o outro em Erlang, e daí de repente a galera saiu e ninguém sabe mais lidar com aquele micro serviço, então você tem menos necessidade de governança.

**[02:31]** Outra coisa, aqui que você tem que pensar, é que quando você está iniciando um projeto, então você não tem noção para que lado vai seu projeto, eu não consigo imaginar algo melhor que isso, eu não consigo imaginar que fazer 10 deploys, fazer observabilidade de 10 sistemas, ter 10 pipelines ICI CD, ter 10 linguagens para eu gerenciar e tudo mais, vai facilitar a minha vida. Então é nesse momento que a gente tem que se ligar, que não é porque eu tenho módulos com textos e etc, que já que está assim, vai para micro serviço. Lembra, nada é simples, se você toma uma decisão, já que está assim, faz isso, talvez você esteja simplificando algo que é extremamente complexo, e raramente você vai definir ou decidir algo complexo com algo extremamente simples.

**[03:38]** Então isso que a gente tem que tomar cuidado. Beleza? Um grande abraço e até o nosso próximo vídeo.

---

← [Segregação de banco de dados](../m01-conceitos-basicos/f323-m01-a07-segregacao-de-banco-de-dados.md) · [Shared Kernel](../m01-conceitos-basicos/f323-m01-a09-shared-kernel.md) →
