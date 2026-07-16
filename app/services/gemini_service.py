"""
===============================================================================
ARQUIVO: gemini_service.py

Responsável por toda comunicação com o Google Gemini.
===============================================================================
"""

# =============================================================================
# IMPORTAÇÕES
# =============================================================================

import os

import google.generativeai as genai
from dotenv import load_dotenv

# =============================================================================
# CARREGA O .ENV
# =============================================================================

load_dotenv()

API_KEY = os.getenv("GOOGLE_API_KEY")

if not API_KEY:
    raise ValueError(
        "A variável GOOGLE_API_KEY não foi encontrada no arquivo .env."
    )

genai.configure(api_key=API_KEY)

# =============================================================================
# CLASSE GEMINI
# =============================================================================


class GeminiService:

    def __init__(self):

        generation_config = {
            "temperature": 0.3,
            "top_p": 0.9,
            "top_k": 40,
            "max_output_tokens": 4096,
        }

        self.modelo = genai.GenerativeModel(
            model_name="gemini-2.5-flash",
            generation_config=generation_config
        )

    # =========================================================================
    # ANALISAR CURRÍCULO
    # =========================================================================

    def analisar_curriculo(self, texto):

        prompt = f"""
Você é um especialista em Recursos Humanos, Recrutamento,
ATS (Applicant Tracking System) e elaboração de currículos.

Analise cuidadosamente o currículo abaixo.

Seja técnico, objetivo e profissional.

Sua resposta deve seguir EXATAMENTE esta estrutura.

==================================================
📊 SCORE ATS
==================================================

Informe uma nota de 0 a 100.

Explique rapidamente o motivo da nota.

==================================================
📝 RESUMO EXECUTIVO
==================================================

Faça um resumo profissional do candidato.

==================================================
💻 HARD SKILLS
==================================================

Liste todas as habilidades técnicas encontradas.

==================================================
🤝 SOFT SKILLS
==================================================

Liste todas as habilidades comportamentais encontradas.

==================================================
✅ PONTOS FORTES
==================================================

Liste os principais diferenciais.

==================================================
⚠ PONTOS FRACOS
==================================================

Liste tudo que pode diminuir as chances de contratação.

==================================================
🔑 PALAVRAS-CHAVE ENCONTRADAS
==================================================

Liste todas as palavras-chave presentes.

==================================================
❌ PALAVRAS-CHAVE IMPORTANTES QUE ESTÃO FALTANDO
==================================================

Liste quais palavras importantes deveriam existir
para melhorar o ATS.

==================================================
💼 EXPERIÊNCIA PROFISSIONAL
==================================================

Analise as experiências.

Informe se estão completas.

Diga o que falta.

==================================================
🎓 FORMAÇÃO
==================================================

Analise a formação acadêmica.

==================================================
📈 COMO MELHORAR O CURRÍCULO
==================================================

Explique exatamente quais melhorias devem ser feitas.

==================================================
✍ CURRÍCULO REESCRITO
==================================================

Reescreva todo o currículo de forma profissional.

Não invente experiências.

Não invente cursos.

Não invente formações.

Melhore apenas a escrita e a organização.

==================================================
📌 CONCLUSÃO
==================================================

Faça uma conclusão final.

Informe se o candidato teria boas chances de ser
chamado para entrevista.

Currículo:

{texto}
"""

        resposta = self.modelo.generate_content(prompt)

        return resposta.text