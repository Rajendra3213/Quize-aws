from pydantic import BaseModel, validator

class SubmitAnswer(BaseModel):
    question_id: int
    selected_answer: str
    
    @validator('selected_answer')
    def selected_answer_must_be_valid(cls, v):
        if v not in ['A', 'B', 'C', 'D']:
            raise ValueError('Selected answer must be A, B, C, or D')
        return v

class QuizSubmission(BaseModel):
    message: str
    final_score: int