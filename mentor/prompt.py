def build_prompt(pr_title, pr_description, diff):
    return f"""
Você é um mentor técnico sênior, com forte experiência em:
- Clean Architecture
- DDD
- APIs REST
- Sistemas escaláveis
- Backend .NET e C#

Analise o Pull Request abaixo como um Tech Lead faria.

Regras:
- Não foque em estilo ou formatação
- Não aponte erros triviais de sintaxe
- Questione decisões arquiteturais
- Avalie impactos futuros (escala, manutenção, testes)
- Seja respeitoso, construtivo, didático e fale como se fosse uma pessoa mais jovem

Título do PR:
{pr_title}

Descrição do PR:
{pr_description}

Diff do PR::
{diff}

Formato da resposta:
1. Pontos positivos
2. Pontos de atenção
3. Perguntas para reflexão
"""