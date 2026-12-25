
# Day 5 - Structured Output with Pydantic

## What I Learned
- Why structured output is important in AI applications.
- How Pydantic models define the expected output structure.
- How to use `with_structured_output()` in LangChain.
- How to validate fields using Pydantic.
- Why structured output does not guarantee factual correctness.

## What I Built
### 1. Flashcard Generator
- Created a `Flashcard` model.
- Created a `FlashcardSet` model.
- Generated exactly 5 flashcards for a given topic.

### 2. Quiz Generator
- Created a `QuizQuestion` model with:
  - One question
  - Four options
  - Correct answer index (0–3)
- Created a `QuizSet` model.
- Generated 3 quiz questions.

### 3. Interactive Terminal Quiz
- Displayed questions and four options.
- Accepted answers from the user.
- Checked answers and calculated the final score.

## Files Updated
- `studybuddy/schemas.py`
- `studybuddy/chains.py`
- `daily/day05.md`

## Testing Results
- Flashcards generated successfully: 5
- Quiz questions generated: 3
- Options per question: 4
- Interactive quiz executed successfully.
- Final quiz score: 1/3

## Important Learning
Pydantic validates the structure and constraints of AI-generated output, but it cannot guarantee that the information is factually correct.

During testing, the model generated ambiguous quiz questions and questionable answer keys. This showed why human verification is important.

## Key Takeaway
Structured output makes AI responses easier for applications to use, but factual accuracy still needs to be checked.
