"""Segmentation d'un document en morceaux traduisibles.

`segment_text` coupe aux frontières naturelles (paragraphes, titres, phrases)
sous une taille maximale en caractères, que le pipeline dérive de la fenêtre
du modèle. `MODEL_TOKEN_LIMITS` vit ici parce que la fenêtre d'un modèle est
une donnée de segmentation ; le provider OpenRouter y ÉCRIT la
fenêtre lue au préflight, d'où l'importance que tous les modules partagent le
même objet dictionnaire, jamais une copie.
"""

import re

# Fallback pour les modèles non listés dans MODEL_TOKEN_LIMITS.
DEFAULT_TOKEN_LIMIT = 128000


MODEL_TOKEN_LIMITS = {
    # OpenAI GPT-6, servis par Codex sur un compte ChatGPT : fenêtres lues dans
    # le catalogue du CLI (models_cache.json, 2026-10-19 ; gpt-6.1-terra le
    # 2026-11-15). L'API annonce 1,05M pour les mêmes modèles : la plus petite
    # des deux valeurs est retenue, un identifiant servant aux deux chemins.
    "gpt-6.1-sol": 500000,
    "gpt-6.1-terra": 500000,
    "gpt-6-sol": 272000,
    "gpt-6-astra": 272000,
    "gpt-6-luna": 272000,
    # OpenAI GPT-5.6. Contexte 1.05M, mais palier
    # tarifaire à 272K tokens d'input : au-delà, 2x input / 1.5x output sur
    # la requête entière.
    "gpt-5.6": 1050000,
    # Seul modèle du CLI Grok depuis le 2026-10-21 : `context_window` de son
    # catalogue (`grok models`, mis en cache dans ~/.grok/models_cache.json).
    "grok-4.7": 256000,
    "grok-4.6": 500000,
    "grok-4.5": 500000,
    "grok-4.3": 1000000,
    "grok-build-0.1": 256000,
    "gpt-5.6-sol": 1050000,
    "gpt-5.6-terra": 1050000,
    "gpt-5.6-luna": 1050000,
    # OpenAI GPT-5.5 series (1M+ context)
    "gpt-5.5": 1050000,
    "gpt-5.5-pro": 1050000,
    # OpenAI GPT-5.4 series
    "gpt-5.4": 400000,
    "gpt-5.4-mini": 400000,
    "gpt-5.4-nano": 400000,
    "gpt-5.4-pro": 400000,
    # OpenAI GPT-5 series — retrait annoncé au 2026-12-11 (gpt-5*, o3*),
    # 2026-10-23 pour o1*/o3-mini/o4-mini/gpt-4.1-nano/gpt-4o.
    "gpt-5.2": 400000,
    "gpt-5.1": 400000,
    "gpt-5": 400000,
    "gpt-5-mini": 400000,
    "gpt-5-nano": 400000,
    "gpt-5.2-pro": 400000,
    "gpt-5-pro": 400000,
    # OpenAI GPT-4.1 series (1M context)
    "gpt-4.1": 1000000,
    "gpt-4.1-mini": 1000000,
    "gpt-4.1-nano": 1000000,
    # OpenAI O-series reasoning
    "o3": 200000,
    "o3-pro": 200000,
    "o3-mini": 200000,
    "o4-mini": 200000,
    "o1": 200000,
    "o1-pro": 200000,
    "o1-mini": 128000,
    "o1-preview": 128000,
    # OpenAI GPT-4o (legacy)
    "gpt-4o": 128000,
    "gpt-4o-mini": 128000,
    "chatgpt-4o-latest": 128000,
    # Anthropic Claude 5.x — `max_input_tokens` lu sur `GET /v1/models` le
    # 2026-10-18 : 1M pour toute la génération, Haiku 5.5 compris.
    "claude-fable-5-2": 1000000,
    "claude-fable-5-1": 1000000,
    "claude-opus-5-5": 1000000,
    "claude-sonnet-5-5": 1000000,
    "claude-haiku-5-5": 1000000,
    "claude-fable-5": 1000000,
    "claude-opus-5": 1000000,
    "claude-sonnet-5": 1000000,
    # Anthropic Claude 4.6+ : 1M context au prix standard (Opus 4.8, 4.7, 4.6,
    # Sonnet 4.6). Haiku 4.5 reste sur 200K (pas dans la liste 1M).
    "claude-opus-4-8": 1000000,
    "claude-opus-4-7": 1000000,
    "claude-opus-4-6": 1000000,
    "claude-sonnet-4-6": 1000000,
    # Anthropic Claude 4.5
    "claude-opus-4-5": 1000000,
    "claude-opus-4-5-20251101": 1000000,
    "claude-sonnet-4-5-20250929": 200000,
    "claude-haiku-4-5": 200000,
    "claude-haiku-4-5-20251001": 200000,
    # Mistral — `max_context_length` lu sur `GET /v1/models` le 2026-09-17 :
    # 262 144 tokens (le « 256k » de la doc est arrondi), 131 072 pour
    # ministral-3b. Le même appel publie la résolution des alias :
    # `mistral-medium-latest` → `mistral-medium-2604` (Medium 3.5),
    # `mistral-small-latest` → `mistral-small-2603` (Small 4). Relu le
    # 2026-11-15 : `mistral-large-latest` → `mistral-large-4` (Large 4,
    # 1 048 576 tokens) ; Large 3 (`mistral-large-2512`) et Medium 3.5 sont
    # dépréciés depuis le 2026-10-31, retrait annoncé au 2027-04-30. Les IDs
    # datés sont là pour qui veut épingler. La gamme Magistral a été retirée
    # le 2026-07-31.
    "mistral-large-latest": 1048576,
    "mistral-large-4": 1048576,
    "mistral-large-2512": 262144,
    "mistral-medium-latest": 262144,
    "mistral-medium-2604": 262144,
    "mistral-medium-3-5": 262144,
    "mistral-small-latest": 262144,
    "mistral-small-2603": 262144,
    "ministral-14b-latest": 262144,
    "ministral-14b-2512": 262144,
    "ministral-8b-latest": 262144,
    "ministral-8b-2512": 262144,
    "ministral-3b-latest": 131072,
    "ministral-3b-2512": 131072,
    # Google Gemini — la limite d'input exacte est 1048576, pas 1000000.
    # gemini-2.0-* et gemini-3-pro-preview ont été arrêtés en 2026.
    # Gemini 4 : `inputTokenLimit` lu sur `GET /v1beta/models` le 2026-11-15.
    # Helium (2026-12-18) et Neon : « 1M-token context window » sur leurs pages
    # de aistudio.google.com/docs/models, relevées le 2026-12-19.
    "gemini-helium": 1048576,
    "gemini-4-neon": 1048576,
    "gemini-4-hydrogen": 1048576,
    "gemini-4-argon": 1048576,
    "gemini-4-carbon": 1048576,
    "gemini-3.8-flash": 1048576,
    "gemini-3.7-flash": 1048576,
    "gemini-3.6-flash": 1048576,
    "gemini-3.5-flash": 1048576,
    "gemini-3.5-flash-lite": 1048576,
    "gemini-3.1-flash-lite": 1048576,
    "gemini-3.1-pro-preview": 1048576,
    "gemini-3.1-flash-lite-preview": 1048576,
    "gemini-3-flash-preview": 1048576,
    "gemini-2.5-pro": 1048576,
    "gemini-2.5-flash": 1048576,
    "gemini-2.5-flash-lite": 1048576,
    # Antigravity CLI (`agy models`, --use_antigravity) : l'effort de
    # raisonnement fait partie de l'identifiant, et aipmt refuse un nom de base
    # seul. Catalogue relevé le 2026-12-19 sur agy 1.6.1 : Gemini 3.8 Flash,
    # Gemini 4 Argon et GPT-OSS en sont sortis, Helium, Neon et Carbon y sont
    # entrés. Fenêtres de chaque famille côté API ; la segmentation plafonne à
    # 16 000 caractères, elles ne comptent qu'en dessous. Les deux
    # « Orchestrator » du catalogue, faits pour piloter des agents, n'y sont pas.
    "gemini-helium-xhigh": 1048576,
    "gemini-helium-high": 1048576,
    "gemini-helium-medium": 1048576,
    "gemini-helium-low": 1048576,
    "gemini-4-neon-xhigh": 1048576,
    "gemini-4-neon-high": 1048576,
    "gemini-4-neon-medium": 1048576,
    "gemini-4-neon-low": 1048576,
    "gemini-4-carbon-high": 1048576,
    "gemini-4-carbon-medium": 1048576,
    "gemini-4-carbon-low": 1048576,
    "gemini-4-hydrogen-xhigh": 1048576,
    "gemini-4-hydrogen-high": 1048576,
    "gemini-4-hydrogen-medium": 1048576,
    "gemini-4-hydrogen-low": 1048576,
    "claude-opus-5-5-high": 1000000,
    "claude-opus-5-5-medium": 1000000,
    "claude-opus-5-5-low": 1000000,
    "claude-sonnet-5-5-high": 1000000,
    "claude-sonnet-5-5-medium": 1000000,
    "claude-sonnet-5-5-low": 1000000,
}


def _find_last_h2_h3_match(segment, min_pos):
    """Retourne le dernier match \\n## ou \\n### à partir de min_pos, ou None."""
    last = None
    for m in re.finditer(r"\n#{2,3} ", segment):
        if m.start() >= min_pos:
            last = m
    return last


def _find_segment_breakpoint(segment, max_length):
    """Index de coupure dans la 2nde moitié du segment.

    Priorité : H2/H3, paragraphe, heading quelconque, fin de phrase, hard cut.
    """
    min_pos = max_length // 2

    heading_match = _find_last_h2_h3_match(segment, min_pos)
    if heading_match:
        return heading_match.start() + 1

    for candidate in (
        segment.rfind("\n\n"),
        segment.rfind("\n#"),
        segment.rfind(". "),
    ):
        if candidate >= min_pos:
            return candidate + 1

    return max_length


def segment_text(text, max_length):
    """Coupure sémantique dans la 2nde moitié de chaque segment, par priorité :
    H2/H3 > paragraphe > heading quelconque > fin de phrase > hard cut.
    Garde une section sémantique complète au début de chaque segment suivant.
    """
    segments = []
    while text:
        if len(text) <= max_length:
            segments.append(text)
            break
        next_index = _find_segment_breakpoint(text[:max_length], max_length)
        segments.append(text[:next_index])
        text = text[next_index:]
    return segments
