---
tipo: material
curso: "Analista de Dados"
disciplina: "Lendo e Escrevendo Arquivos"
modulo: "Copiando e movendo arquivos"
aula: 5
titulo: "Quiz – Copiando e movendo arquivos"
duracao: ""
status: material
conteudo_id: 62453
video_id: ""
temas: []
---

# Quiz – Copiando e movendo arquivos

[Analista de Dados](../../00-analista-de-dados.md) › [Lendo e Escrevendo Arquivos](../da34-lendo-e-escrevendo-arquivos.md) › [Copiando e movendo arquivos](da34-m02-copiando-e-movendo-arquivos.md)

← [DESAFIO – Organizando Arquivos por extensão](../m02-copiando-e-movendo-arquivos/da34-m02-a04-desafio-organizando-arquivos-por-extensao.md) · [Lendo e Escrevendo Arquivos de Texto](../m03-lendo-diferentes-tipos-de-arquivos/da34-m03-a01-lendo-e-escrevendo-arquivos-de-texto.md) →

## Conteúdo do material

Questionário da plataforma: só perguntas e alternativas, sem gabarito.

**1. Qual função do módulo shutil deve ser utilizada para copiar um arquivo preservando metadados como data de criação?**

- shutil.copyfile()
- shutil.copy()
- shutil.copy2()
- shutil.move()

**2. O que será impresso ao executar o código abaixo, assumindo que a pasta backup não existia antes da execução? from pathlib import Path pasta = Path("backup") pasta.mkdir(exist_ok=True) print(pasta.exists())**

- False
- O código gera um erro
- True
- None

**3. Qual a principal diferença entre shutil.make_archive() e shutil.unpack_archive()?**

- shutil.make_archive() cria um arquivo compactado, enquanto shutil.unpack_archive() extrai arquivos compactados.
- shutil.make_archive() é usado para copiar arquivos, enquanto shutil.unpack_archive() é usado para mover arquivos.
- Não há diferença, ambos realizam a mesma função.
- shutil.make_archive() deleta arquivos antes da compactação, enquanto shutil.unpack_archive() mantém os arquivos originais.

**4. Para excluir um diretório e todo o seu conteúdo, utilizamos o método __________ do módulo shutil.**

- shutil.rmtree()
- os.path.exists()
- os.remove()
- pathlib.Path.rmdir()

**5. I. shutil.move() pode ser utilizado para mover tanto arquivos quanto diretórios. II. os.remove() pode ser usado para excluir diretórios vazios.**

- I – Verdadeira; II – Verdadeira
- I – Verdadeira; II – Falsa
- I – Falsa; II – Falsav
- I – Falsa; II – Verdadeira

---

← [DESAFIO – Organizando Arquivos por extensão](../m02-copiando-e-movendo-arquivos/da34-m02-a04-desafio-organizando-arquivos-por-extensao.md) · [Lendo e Escrevendo Arquivos de Texto](../m03-lendo-diferentes-tipos-de-arquivos/da34-m03-a01-lendo-e-escrevendo-arquivos-de-texto.md) →
