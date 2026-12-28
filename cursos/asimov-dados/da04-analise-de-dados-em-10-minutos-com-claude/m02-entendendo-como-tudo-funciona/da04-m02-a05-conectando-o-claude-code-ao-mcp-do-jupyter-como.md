---
tipo: material
curso: "Analista de Dados"
disciplina: "Análise de dados em 10 minutos com Claude Code"
modulo: "Entendendo como tudo funciona"
aula: 5
titulo: "Conectando o Claude Code ao MCP do Jupyter: como evitar o erro de timeout"
duracao: ""
status: material
conteudo_id: 86797
video_id: ""
temas: []
---

# Conectando o Claude Code ao MCP do Jupyter: como evitar o erro de timeout

[Analista de Dados](../../00-analista-de-dados.md) › [Análise de dados em 10 minutos com Claude Code](../da04-analise-de-dados-em-10-minutos-com-claude.md) › [Entendendo como tudo funciona](da04-m02-entendendo-como-tudo-funciona.md)

← [Jupyter MCP: conectando o Claude ao Notebook](../m02-entendendo-como-tudo-funciona/da04-m02-a04-jupyter-mcp-conectando-o-claude-ao-notebook.md) · [Pré-requisitos para rodar o projeto](../m02-entendendo-como-tudo-funciona/da04-m02-a06-pre-requisitos-para-rodar-o-projeto.md) →

Material: <https://drive.google.com/file/d/1YAxiCA97EGnPjOj1Snh2x2CmtZBDex7a/view?usp=sharing>

## Conteúdo

Nesta aula você vai aprender a resolver o erro mais comum ao conectar o MCP `jupyter` ao Claude Code e a configurar o Jupyter para que o problema não volte.

#### O problema

Ao rodar `/mcp` no Claude Code, o servidor `jupyter` aparece como falho:

```
Failed to reconnect to jupyter: MCP server jupyter connection timed out after 30000ms
```

O seu `.mcp.json` está correto e o pacote está instalado, mas a conexão não acontece.![imagem](https://hub.asimov.academy/wp-content/uploads/2026/09/erro_mcp.png)![imagem](https://hub.asimov.academy/wp-content/uploads/2026/09/timeout_mcp-1024x269.png)

#### Por que isso acontece

O `jupyter-mcp-server` só responde ao Claude Code depois de conseguir falar com o Jupyter em `http://localhost:8888`. Ao iniciar, ele consulta o endereço `http://localhost:8888/api/status` e espera o Jupyter aceitar a conexão.

Quando você inicia o Jupyter com o comando padrão (`jupyter lab`), ele gera um **token aleatório** de segurança. O `.mcp.json` não conhece esse token, então:

1. O Jupyter recusa a consulta do MCP com o erro HTTP **403**.
2. O servidor MCP tenta de novo por 30 segundos e desiste.
3. O Claude Code também desiste após 30 segundos e mostra `connection timed out`.

Ou seja: o problema não está no MCP nem no Claude Code, e sim no token do Jupyter.

#### Solução rápida: iniciar o Jupyter sem token

Feche o Jupyter que estiver aberto (salve seus notebooks antes) e inicie com:

```
python -m jupyterlab --IdentityProvider.token=""
```

Se o comando `jupyter` funciona no seu terminal, `jupyter lab --IdentityProvider.token=""` faz o mesmo.

Em seguida, reinicie o Claude Code na pasta do projeto ou rode `/mcp` e reconecte o `jupyter`.

#### Solução permanente: configurar o Jupyter uma única vez

Digitar a flag toda vez é chato. Para que qualquer forma de iniciar o Jupyter já venha sem token, use o arquivo de configuração.

##### Passo 1: gerar o arquivo de configuração

```
```

```
python -m jupyter server --generate-config
```

> Usamos `python -m jupyter` em vez de só `jupyter` porque, em algumas instalações (principalmente no Windows), o comando `jupyter` não fica disponível no terminal. Com `python -m` funciona sempre.

O arquivo `jupyter_server_config.py` é criado na pasta `.jupyter` do seu usuário:

| Sistema | Caminho |
|---|---|
| Windows | `C:\Users\SEU_USUARIO\.jupyter\jupyter_server_config.py` |
| macOS / Linux | `~/.jupyter/jupyter_server_config.py` |

> Se o arquivo já existir, o comando pergunta se deseja sobrescrever. Responda **N** (não) e apenas edite o arquivo que já existe.

Para confirmar em quais pastas o Jupyter procura configurações, rode `python -m jupyter --paths` e veja a lista `config`.

##### Passo 2: desativar o token

Abra o arquivo em qualquer editor de texto e adicione esta linha no final:

```
c.IdentityProvider.token = ''
```

Salve o arquivo.

##### Passo 3: reiniciar o Jupyter

Feche o Jupyter e inicie normalmente, sem nenhuma flag:

```
python -m jupyterlab
```

A partir de agora, ele sempre inicia sem token.

#### Como conferir se deu certo

Com o Jupyter rodando, no Claude Code, rode `/mcp`. O servidor `jupyter` deve aparecer como conectado.![imagem](https://hub.asimov.academy/wp-content/uploads/2026/09/mcp_connected.png)

#### Atenção à segurança

Sem token, **qualquer programa da sua máquina** que acessar `localhost:8888` consegue executar código Python como se fosse você. Em um computador pessoal, usando apenas `localhost`, isso costuma ser aceitável. Mesmo assim:

- **Nunca** inicie o Jupyter com `--ip=0.0.0.0` nem exponha a porta 8888 na rede quando o token estiver desativado.
- Em computador compartilhado, servidor ou nuvem, prefira a alternativa abaixo.

#### Alternativa: manter o token, mas fixo

Se você não quer desativar o token, defina um valor fixo que o MCP também conheça.

No `jupyter_server_config.py`:

```
c.IdentityProvider.token = 'minhasenha'
```

E no `.mcp.json`:

```
{
  "mcpServers": {
    "jupyter": {
      "command": "uvx",
      "args": ["jupyter-mcp-server@latest"],
      "env": {
        "ALLOW_IMG_OUTPUT": "true",
        "JUPYTER_URL": "http://localhost:8888",
        "JUPYTER_TOKEN": "minhasenha"
      }
    }
  }
}
```

Troque `minhasenha` por uma senha sua. Se o `.mcp.json` for para um repositório, não coloque a senha nele.

#### Dicas extras

- **A primeira execução pode demorar.** Com o cache vazio, o `uvx` baixa cerca de 140 pacotes, o que pode passar dos 30 segundos e causar o mesmo timeout. Inicie o Claude Code com mais tempo de espera: 

   - PowerShell: `$env:MCP_TIMEOUT=60000; claude`
   - macOS / Linux: `MCP_TIMEOUT=60000 claude`
- **O Jupyter precisa estar rodando antes.** O servidor MCP depende dele. Sem o Jupyter aberto, o resultado é o mesmo timeout.
- **Fixe a versão.** Trocar `jupyter-mcp-server@latest` por uma versão específica, como `jupyter-mcp-server==2.2.2`, evita novos downloads a cada versão publicada.

---

← [Jupyter MCP: conectando o Claude ao Notebook](../m02-entendendo-como-tudo-funciona/da04-m02-a04-jupyter-mcp-conectando-o-claude-ao-notebook.md) · [Pré-requisitos para rodar o projeto](../m02-entendendo-como-tudo-funciona/da04-m02-a06-pre-requisitos-para-rodar-o-projeto.md) →
