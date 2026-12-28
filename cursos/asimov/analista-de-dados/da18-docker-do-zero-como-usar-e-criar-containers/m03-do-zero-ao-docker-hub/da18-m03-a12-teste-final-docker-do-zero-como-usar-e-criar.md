---
tipo: material
curso: "Analista de Dados"
disciplina: "Docker do Zero: como usar e criar containers rodando Python"
modulo: "Do Zero ao Docker Hub"
aula: 12
titulo: "Teste Final – Docker do zero – como usar e criar containers rodando Python"
duracao: ""
status: material
conteudo_id: 82363
video_id: ""
temas: []
---

# Teste Final – Docker do zero – como usar e criar containers rodando Python

[Analista de Dados](../../00-analista-de-dados.md) › [Docker do Zero: como usar e criar containers rodando Python](../da18-docker-do-zero-como-usar-e-criar-containers.md) › [Do Zero ao Docker Hub](da18-m03-do-zero-ao-docker-hub.md)

← [Quiz 3 – Docker do zero – como usar e criar containers rodando Python](../m03-do-zero-ao-docker-hub/da18-m03-a11-quiz-3-docker-do-zero-como-usar-e-criar.md)

## Conteúdo do material

Questionário da plataforma: só perguntas e alternativas, sem gabarito.

**1. Qual alternativa descreve corretamente o papel do ENTRYPOINT em um Dockerfile?**

- Define o volume padrão do container.
- Define a imagem base utilizada pelo Dockerfile.
- Define o usuário padrão que executará o container.
- Define o comando executado automaticamente quando o container inicia.

**2. Analise as afirmações abaixo sobre Docker Layers e identifique a alternativa que contém apenas afirmações verdadeiras: I. Cada instrução de um Dockerfile pode gerar uma nova layer na imagem final. II. Layers permitem reutilização e cache durante o processo de build. III. Alterar uma instrução no topo do Dockerfile invalida apenas aquela layer, sem afetar as seguintes. IV. Layers ajudam a reduzir o uso de armazenamento ao permitir compartilhamento entre imagens.**

- Apenas II, III e IV
- Apenas I e II
- Apenas I, II e IV
- Todas as afirmações são verdadeiras

**3. Qual alternativa representa corretamente a função do comando abaixo? docker save -o alpine-zero.tar alpine-zero**

- Exporta um container em execução para um arquivo TAR.
- Salva a imagem Docker alpine-zero em um arquivo TAR para posterior reutilização ou transferência.
- Remove a imagem alpine-zero do sistema e cria um backup automático no Docker Hub.
- Compacta apenas os volumes associados à imagem alpine-zero.

**4. Compare os conceitos de Docker Image e Docker Container. Qual alternativa está correta?**

- Imagens locais substituem definitivamente o Docker Hub após o primeiro docker pull, tornando-o desnecessário.
- Uma imagem local é a versão em execução de um repositório do Docker Hub, enquanto o Docker Hub é apenas um arquivo de configuração.
- O Docker Hub funciona como um repositório remoto onde imagens são armazenadas e compartilhadas, enquanto a imagem local representa a cópia dessa imagem já disponível para uso na máquina do usuário.
- O Docker Hub é uma cópia temporária das imagens locais, criada automaticamente durante o docker build.

**5. Analise o trecho abaixo: docker logs loja1 Qual é a finalidade desse comando?**

- Criar um volume persistente para os logs do container.
- Mostrar os logs produzidos pelo container loja1.
- Reiniciar o serviço de logs do Docker Engine.
- Exportar os logs do container para um arquivo TAR.

**6. Analise o código abaixo: FROM python:3.13.5-bookworm AS build RUN apt-get update && apt-get install -y cron RUN useradd -m asimov RUN pip install -r requirements.txt FROM build AS development ENV ENV=development CMD ["python", "app.py", "--reload"] FROM build AS production ENV ENV=production COPY . /app CMD ["gunicorn", "app:app"] Qual é a finalidade principal do estágio build?**

- Substituir o uso de docker-compose no projeto.
- Servir como estágio base compartilhado, reaproveitado tanto pelo estágio de desenvolvimento quanto pelo de produção.
- Executar testes automatizados antes do deploy.
- Publicar a imagem final diretamente no Docker Hub.

**7. Analise o trecho abaixo: VOLUME /data Qual é a finalidade dessa instrução no Dockerfile?**

- Transformar o diretório /data em uma variável de ambiente.
- Instalar automaticamente pacotes dentro do diretório /data.
- Compartilhar automaticamente o diretório /data com todos os containers do sistema.
- Declarar um ponto de persistência de dados dentro do container.

**8. Compare Docker Hub e imagens locais. Qual alternativa descreve corretamente a relação entre eles?**

- O Docker Hub sincroniza automaticamente todas as imagens locais do host, sem necessidade de comandos manuais.
- Imagens locais substituem a necessidade do Docker Hub, pois ambas armazenam os mesmos dados no host.
- Imagens locais são cópias temporárias que o Docker Hub cria automaticamente durante o docker run.
- O Docker Hub é um repositório remoto de onde imagens podem ser baixadas (docker pull) para se tornarem imagens locais, ou para onde imagens locais podem ser enviadas (docker push) após serem criadas ou baixadas.

**9. Qual alternativa descreve corretamente a função do comando docker exec -it teste-pid bash?**

- Cria uma nova imagem Docker chamada teste-pid baseada no Ubuntu.
- Executa um shell Bash interativo dentro de um container já em execução.
- Remove o container teste-pid após abrir um terminal Bash.
- Reinicia o container teste-pid em modo interativo.

**10. Qual alternativa descreve corretamente a principal função do tail --retry -f /data/logs/loja.log utilizado no entrypoint.sh?**

- Fazer backup automático dos logs para o Docker Hub.
- Reiniciar o cron caso o arquivo de log não exista.
- Compactar automaticamente os arquivos de log antigos.
- Monitorar continuamente o arquivo de log e enviar sua saída para o stdout do container.

---

← [Quiz 3 – Docker do zero – como usar e criar containers rodando Python](../m03-do-zero-ao-docker-hub/da18-m03-a11-quiz-3-docker-do-zero-como-usar-e-criar.md)
