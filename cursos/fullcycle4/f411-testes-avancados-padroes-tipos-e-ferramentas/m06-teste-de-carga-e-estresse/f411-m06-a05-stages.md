---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Testes avançados: Padrões, tipos e ferramentas"
modulo: "Teste de carga e estresse"
aula: 5
titulo: "Stages"
duracao: "04:44"
status: transcrita
conteudo_id: 16056
video_id: "9b37e73f-6ed7-4f24-8fdb-ac7c6c6bdca4"
temas: []
---

# Stages

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Testes avançados: Padrões, tipos e ferramentas](../f411-testes-avancados-padroes-tipos-e-ferramentas.md) › [Teste de carga e estresse](f411-m06-teste-de-carga-e-estresse.md)

← [Escrevendo o primeiro teste](../m06-teste-de-carga-e-estresse/f411-m06-a04-escrevendo-o-primeiro-teste.md) · [Checks](../m06-teste-de-carga-e-estresse/f411-m06-a06-checks.md) →

## Transcrição

**[00:00]** Na configuração que nós definimos na aula anterior, nós não temos uma variação na carga, ou seja, nós começamos com 5 usuários acessando a nossa aplicação e depois de 20 segundos, que é o tempo que dura o nosso teste, nós finalizamos também com 5 usuários acessando a nossa aplicação. Não há nenhuma variação. Porém, na vida real, nós temos momentos em que a nossa aplicação é acessada. por menos usuários do que a média, nós temos ali também momentos em que a quantidade de usuários acessando a aplicação está mais ou menos na média, e nós temos também momentos de pico de acesso. Nós conseguimos estimular esses cenários utilizando aqui stages. Então eu vou remover essa configuração que nós já havíamos definido e vou colocar aqui os nossos stages. Primeiro nós temos o que geralmente nós chamamos de ramp-up, porque nós começamos com zero usuários virtuais, nós não temos nenhum usuário acessando, porém nós aumentamos de forma gradativa a quantidade de usuários até que chegue num determinado target. Então nesse primeiro stage aqui o que nós estamos definindo é que durante 30 segundos eu quero que o K6 adicione usuários de forma gradual, de forma constante, até que atinja o final desses 30 segundos sem usuários.

**[01:09]** Na verdade está até errado aqui o comentário, nós queremos de 0 a 100 em 30 segundos. Bom, depois nós geralmente temos um período de sustentação, de estabilização, então por um minuto nós vamos manter o nosso target como sendo 100, por um minuto nós vamos simular ali a utilização normal do nosso sistema. Depois nós queremos simular um aumento de acesso, um pico de acesso na nossa aplicação. Então por 30 segundos nós vamos aumentar de forma gradativa esse pico de acesso por um minuto, aqui não há nem aumento e nem decréscimo de usuários, e por fim nós finalizamos, nós poderíamos aqui também colocar o target como sendo 100, por exemplo, para a gente diminuir de uma forma um pouco mais rápida, em 30 segundos nós queremos atingir a quantidade de 100, depois nós estabilizamos e depois nós diminuímos para 0.

**[02:06]** Porém, eu já quis descer aqui do pico de acesso, da quantidade máxima de acessos, para a quantidade mínima, para 0. O que nós chamamos de ramptown, certo? Então, essa daqui é uma forma de nós controlarmos a variação de carga da nossa aplicação, onde nós simularmos para nós termos um cenário um pouco mais próximo da realidade. Vamos executar aqui para nós darmos uma olhada no comportamento desses testes agora. Então vamos rodar k6 run não fun, run load deixa eu navegar aqui até o diretório load testes, beleza. Agora k6 run load test. s e aqui observe que nós temos a quantidade de usuários aumentando de forma gradativa então nós vamos aumentar aqui até 200 usuários a verdade 200 é a quantidade máxima durante 30 segundos nós esperamos chegar até em usuários até que nós chegamos em 50 aos 15 segundos, então nós estamos aqui aumentando corretamente.

**[03:07]** Vamos aguardar mais alguns instantes aqui para nós finalizarmos esse período de ramp-up e chegarmos até o período de carga sustentada. E beleza, 30 segundos nós temos aqui sem usuários. Observe que agora nós não temos mais o aumento de usuários, nós vamos começar a aumentar aqui a quantidade de usuários depois de um minuto, quando chegar em um minuto e trinta. Estamos agora nos aproximando aí do próximo stage, então em um minuto e trinta nós começamos a aumentar a quantidade de usuários virtuais acessando a nossa API. Nós chegamos então aqui já ao período de estabilização, já fazem vinte e cinco segundos aproximadamente que nós estamos nessa fase de estabilização, já fazem 25 segundos aproximadamente que nós estamos nessa fase de estabilização, não há mais aumento e nem decréscimo por enquanto, porém quando nós chegarmos aqui à marca de 3 minutos, nós vamos começar a decrescer e ao final de 1 minuto, após esse período, nós teremos ali todos os nossos usuários já sem acessar a nossa aplicação, nós já não teremos mais nenhum usuário, na verdade, acessando a nossa aplicação.

**[04:06]** Estamos nos aproximando agora do final da execução dos nossos testes, observe que nós temos somente 10 usuários aqui, e beleza, já não temos mais nenhum usuário, e nós temos aqui todas as nossas métricas. Então, a utilização de stages é algo bem comum quando nós falamos em teste de carga, nós vamos utilizá-los aí para simular os cenários mais próximos da realidade. Mas basicamente nós temos um ramp-up, nós temos um período ali de estabilização de carga sustentada, depois nós simulamos um pico de acesso, um aumento na quantidade de usuários, e depois nós estabilizamos novamente e por fim nós finalizamos os nossos testes com o ramp-down.

---

← [Escrevendo o primeiro teste](../m06-teste-de-carga-e-estresse/f411-m06-a04-escrevendo-o-primeiro-teste.md) · [Checks](../m06-teste-de-carga-e-estresse/f411-m06-a06-checks.md) →
