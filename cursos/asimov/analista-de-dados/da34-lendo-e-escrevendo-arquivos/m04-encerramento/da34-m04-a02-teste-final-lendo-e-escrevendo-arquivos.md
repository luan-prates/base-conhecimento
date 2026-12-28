---
tipo: material
curso: "Analista de Dados"
disciplina: "Lendo e Escrevendo Arquivos"
modulo: "Encerramento"
aula: 2
titulo: "Teste final – Lendo e Escrevendo Arquivos"
duracao: ""
status: material
conteudo_id: 62456
video_id: ""
temas: []
---

# Teste final – Lendo e Escrevendo Arquivos

[Analista de Dados](../../00-analista-de-dados.md) › [Lendo e Escrevendo Arquivos](../da34-lendo-e-escrevendo-arquivos.md) › [Encerramento](da34-m04-encerramento.md)

← [Finalização](../m04-encerramento/da34-m04-a01-finalizacao.md)

## Conteúdo do material

Questionário da plataforma: só perguntas e alternativas, sem gabarito.

**1. Qual o atributo do objeto pathlib.Path retorna a extensão de um arquivo?**

- .suffix
- .get_ext()
- .file_ext
- .extension()

**2. Qual a diferença entre shutil.copytree() e shutil.move()?**

- shutil.copytree() copia diretórios inteiros, enquanto shutil.move() move arquivos ou diretórios.
- Ambas realizam a mesma função, apenas com nomes diferentes.
- shutil.copytree() só funciona com arquivos, enquanto shutil.move() funciona apenas com pastas.
- shutil.move() copia diretórios, mas não pode movê-los.

**3. Qual das opções abaixo não é uma função do módulo shutil?**

- shutil.move()
- shutil.copy()
- shutil.rmtree()
- shutil.rename()

**4. I. O comando os.remove("arquivo.txt") pode gerar um erro se o arquivo não existir. II. Para evitar esse erro, pode-se usar os.path.exists("arquivo.txt") antes de remover o arquivo.**

- I – Verdadeira; II – Verdadeira
- I – Falsa; II – Falsa
- I – Falsa; II – Verdadeira
- I – Verdadeira; II – Falsa

**5. I. O modo 'w' sobrescreve o arquivo caso ele já exista. II. O modo 'a' adiciona conteúdo ao final de um arquivo existente sem apagá-lo.**

- I – Falsa; II – Verdadeira
- I – Verdadeira; II – Verdadeira
- I – Falsa; II – Falsa
- I – Verdadeira; II – Falsa

**6. O que será impresso ao executar o código abaixo? from pathlib import Path pasta = Path("nova_pasta") pasta.mkdir(exist_ok=True) if pasta.exists(): print("Pasta criada!") else: print("Erro ao criar a pasta.")**

- O código gera um erro, pois mkdir() não aceita o argumento exist_ok.
- "Erro ao criar a pasta."
- Nenhuma saída, pois mkdir() não imprime nada.
- "Pasta criada!"

**7. Qual será a saída do seguinte código? from pathlib import Path path = Path("C:/Users/usuario/Documents/arquivo.txt") print(path.parent)**

- C:/Users/usuario/Documents/arquivo
- C:/Users
- C:/
- C:/Users/usuario/Documents

**8. I. O método .is_absolute() verifica se um caminho é absoluto. II. O atributo .parent retorna o diretório pai do caminho especificado.**

- I – Verdadeira; II – Verdadeira
- I – Falsa; II – Verdadeira
- I – Falsa; II – Falsa
- I – Verdadeira; II – Falsa

**9. Para verificar o diretório atual de trabalho em que o Python está sendo executado, utilizamos o comando __________.**

- Path.get_working_directory()
- os.get_cwd()
- Path.current_dir()
- Path.cwd()

**10. O método do módulo shutil que permite compactar pastas em Python é __________.**

- shutil.zip_folder()
- shutil.pack()
- shutil.compress()
- shutil.make_archive()

---

← [Finalização](../m04-encerramento/da34-m04-a01-finalizacao.md)
