from .prompts.agent import *

PROMPTS_MAP = {

    # dual agent
    "main_agent_system_promptv72":main_agent_system_promptv72,

    # single agent
    "dp_system_prompt_inferv1":SYSTEM_PROMPT_INFERv1,

    # summary related
    "visit_logger_system_prompt_v2":visit_logger_system_prompt_v2,


    "search_logger_system_prompt_1228_rerankextractionfold":search_logger_system_prompt_1228_rerankextractionfold,
}
