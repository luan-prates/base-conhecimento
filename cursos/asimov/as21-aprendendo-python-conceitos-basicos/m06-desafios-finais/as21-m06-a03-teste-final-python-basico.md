---
tipo: material
curso: "Engenheiro de Agentes de IA"
disciplina: "Aprendendo Python: Conceitos Básicos"
modulo: "Desafios finais"
aula: 3
titulo: "Teste final – Python Básico"
duracao: ""
status: material
conteudo_id: 61853
video_id: ""
temas: []
---

# Teste final – Python Básico

[Engenheiro de Agentes de IA](../../00-engenheiro-de-agentes-de-ia.md) › [Aprendendo Python: Conceitos Básicos](../as21-aprendendo-python-conceitos-basicos.md) › [Desafios finais](as21-m06-desafios-finais.md)

← [Desafio – baralho de cartas](../m06-desafios-finais/as21-m06-a02-desafio-baralho-de-cartas.md) · [Para onde seguir?](../m06-desafios-finais/as21-m06-a04-para-onde-seguir.md) →

## Conteúdo do material

Questionário da plataforma: só perguntas e alternativas, sem gabarito.

**1. Sobre o método list.append(), qual das alternativas é correta?**

- Adiciona o elemento à lista e retorna a lista modificada.
- Adiciona o elemento à lista e retorna o elemento adicionado.
- Cria uma nova lista com o elemento adicionado e retorna essa nova lista.
- Adiciona o elemento à lista e retorna None.

**2. Qual comando, utilizando o módulorandom, gera um número inteiro aleatório entre 5 e 15, inclusive?**

- random.uniform(5, 15)
- random.randrange(5, 15)
- random.randint(5, 15)
- random.choice(range(5, 15))

**3. Considere o módulo meu_modulo.py com o seguinte conteúdo: def minha_funcao(): print('Rodando minha_funcao do módulo meu_modulo!') return 10 x = 30 Qual será a saída do seguinte script? import meu_modulo as mm resultado = mm.minha_funcao() print(resultado) print(mm.x)**

- Imprime apenas 10 e 30
- Imprime 10, 30 e depois “Rodando minha_funcao do módulo meu_modulo!”
- Gera erro, pois a variável x não pode ser acessada
- Imprime “Rodando minha_funcao do módulo meu_modulo!”, depois 10 e 30

**4. Qual módulo da biblioteca padrão é recomendado para medir o tempo de execução de um script?**

- math
- os
- time
- datetime

**5. Dado o seguinte trecho de código que manipula uma lista: lista = [1, 2, 3] resultado = lista.append(4) Qual é o valor de resultado e o estado final da lista?**

- resultado contém 4 e lista permanece inalterada
- resultado contém None e lista é modificada para [1, 2, 3, 4]
- resultado contém [1, 2, 3, 4]
- resultado contém [4] e lista não é alterada

**6. Considere o seguinte código: def funcao_complexa(param1, param2=5, param3=10, param4=0): return param1 + param2 + param3 + param4 Qual será o resultado da chamada funcao_complexa(3, param3=7)?**

- 25
- 3
- 15
- 20

**7. Qual das alternativas abaixo demonstra corretamente como importar somente a função minha_funcao do módulo meu_modulo e renomeá-la para mf?**

- from meu_modulo import mf as minha_funcao
- import minha_funcao from meu_modulo as mf
- import meu_modulo as mf
- from meu_modulo import minha_funcao as mf

**8. Se texto = 'Python', qual será o comportamento após a execução do código abaixo? retorno = texto.upper() print(texto) print(retorno)**

- texto será alterado para ‘PYTHON’ e retorno exibirá None.
- texto será exibido como ‘Python’ e retorno como ‘PYTHON’.
- Ambos serão alterados para ‘PYTHON’.
- Ambos, texto e retorno, serão exibidos como ‘Python’.

**9. Qual módulo da biblioteca padrão do Python deve ser utilizado para obter o diretório de trabalho atual do sistema?**

- datetime
- math
- os
- time

**10. Qual é o efeito do método str.upper() aplicado a um string?**

- Remove espaços em branco do início e do fim.
- Converte todos os caracteres para maiúsculas.
- Substitui os dígitos por seus equivalentes em palavras.
- Converte todos os caracteres para minúsculas.

**11. Qual será o resultado da chamada abaixo, considerando a função definida? def combinar_textos(texto1, texto2='!'): return texto1 + texto2 resultado = combinar_textos(texto2='??', texto1='Oi')**

- 'Oi??'
- Gera erro
- '??Oi'
- 'Oi!'

---

← [Desafio – baralho de cartas](../m06-desafios-finais/as21-m06-a02-desafio-baralho-de-cartas.md) · [Para onde seguir?](../m06-desafios-finais/as21-m06-a04-para-onde-seguir.md) →
