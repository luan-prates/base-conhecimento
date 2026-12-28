---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Testes avançados: Padrões, tipos e ferramentas"
modulo: "Teste de carga e estresse"
aula: 8
titulo: "SharedArray"
duracao: "04:52"
status: transcrita
conteudo_id: 16059
video_id: "a7473fa3-8d70-4ddb-a84f-29e18026d61b"
temas: []
---

# SharedArray

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Testes avançados: Padrões, tipos e ferramentas](../f411-testes-avancados-padroes-tipos-e-ferramentas.md) › [Teste de carga e estresse](f411-m06-teste-de-carga-e-estresse.md)

← [Setup e Teardown](../m06-teste-de-carga-e-estresse/f411-m06-a07-setup-e-teardown.md) · [Cenários](../m06-teste-de-carga-e-estresse/f411-m06-a09-cenarios.md) →

## Transcrição

**[00:00]** Pessoal, para a gente resolver o problema de consumo de memória que eu mencionei na aula anterior, nós precisamos utilizar um objeto especial disponibilizado pelo K6, que é o SharedArray. Nós importamos ele aqui do K6 barra data. O nome já sugere que a ideia aqui é nós termos uma lista compartilhada em memória que será acessada por todos os usuários virtuais. Dessa forma, nós não temos uma cópia das informações. Para isso, nós vamos aqui definir uma constante, que eu vou chamar de payload, tá? Pode ser qualquer nome. Nós vamos instanciar o shared array. Nós precisamos passar aqui um nome para essa lista compartilhada, que eu vou chamar de payload. Pode ser qualquer nome, tá? E o segundo parâmetro aqui é uma função que vai retornar essa lista que será compartilhada. Então, nós vamos aqui simplesmente copiar aquilo que nós fizemos aqui para o payload da função de setup.

**[00:50]** Eu vou pegar essa parte aqui, vou copiar aqui para dentro. Você poderia colocar aqui qualquer outro processamento, se é o carregamento de um arquivo, você colocaria aqui dentro dessa função. Então, seja lá o que for, você colocaria dentro dessa função. E agora basta nós acessarmos esse payload e o acesso a esse payload é igual ao acesso que nós fazemos utilizando um array comum. Então nós vamos primeiro remover aqui esse payload da função de setup beleza? E agora ao invés de acessar data.payload nós vamos acessar simplesmente payload e beleza nós não precisamos alterar mais nada, eu acho que somente com isso nós já teremos aqui a nossa aplicação ou os nossos testes funcionando. Vamos executar, beleza, nós temos aqui o log dos IDs que estão sendo gerados e nós, aparentemente, não temos nenhum problema com a execução.

**[01:42]** Vamos aguardar aqui os 15 segundos de execução que eu configurei aqui, para nós verificarmos se os nossos checks estão ok. Beleza, nós temos aqui que todos os requests se tornaram 200, e nenhum dos nossos resultados foi uma lista vazia. Então, dessa forma nós conseguimos otimizar bastante os nossos testes. Algo que você pode imaginar aí é o seguinte, bom, por que eu preciso utilizar esse shared array? Eu não poderia simplesmente fazer o seguinte, deixa eu criar aqui uma cópia dessa linha, eu vou comentar aqui a primeira que nós fizemos e eu vou simplesmente instanciar payload ou inicializar payload com esse array dessa forma. Bom, se nós executarmos, nós veremos que vai funcionar, tá? Então, nós temos aqui o log, beleza, aparentemente tudo ok. O problema é que se nós colocarmos aqui um console.log e eu vou colocar aqui init e vou executar novamente. Observe que nós temos aqui o log de init várias vezes.

**[02:40]** Por quê? Porque esse init aqui ele é executado para cada usuário virtual. Então, todo o código que está fora dessas funções de setup, default e turn-out, é executado para cada VU que é adicionada ao nosso teste, ou para cada usuário virtual que é adicionado à execução dos nossos testes, certo? Então, nunca faça isso, nunca inicialize muitas informações, nunca carregue muitas informações em memória fora do setup ou fora do shared array. Dê preferência para o shared array porque ele realmente é otimizado, ele realmente vai trazer uma melhoria de desempenho para a execução dos seus testes. Inclusive, caso você queira entender um pouco melhor como ele funciona, eu recomendo que você dê uma olhada na documentação. Aqui ele traz algumas características técnicas sobre a performance, não é o escopo aqui do nosso curso, porém, você pode aprender bastante com a leitura dessa documentação.

**[03:36]** Ele faz um benchmarking bem específico, tá? Então, não quer dizer que você sempre terá esse resultado ao utilizar o Shared Array, porém, pode pode servir de base. E a documentação mostra que quando nós estamos trabalhando com poucas informações, com poucos itens dentro da nossa lista, o ganho de consumo de memória e de utilização de CPU não é tão significativo. Observe que nós temos aqui 213 versus 224 MB de utilização de memória. Então nós temos aqui um ganho de, sei lá, 10 MB de memória. Então, é pouca coisa. Em termos de CPU, nós temos até uma perda aqui em alguns cenários. Agora, quando nós falamos em uma lista com 1 milhão ou 100 mil itens dentro dessa lista, aí sim, o ganho de performance já é bem grande.

**[04:24]** itens dentro dessa lista e sim, aí o ganho de performance já é bem grande, tá? Observe que para memória compartilhada nós estamos utilizando aqui de 238 a 275 MB, enquanto ao inicializar a lista no código de init, sem utilizar o shared array, nós estamos consumindo entre 8 e 9 GB de memória. Então, utilize sempre o shared array, mesmo que para um cenário com poucas informações, o ganho não seja tão significativo. Certo? Vejo você na nossa próxima aula.

---

← [Setup e Teardown](../m06-teste-de-carga-e-estresse/f411-m06-a07-setup-e-teardown.md) · [Cenários](../m06-teste-de-carga-e-estresse/f411-m06-a09-cenarios.md) →
