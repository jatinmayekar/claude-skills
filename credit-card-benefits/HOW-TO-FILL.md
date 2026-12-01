# How to build your own /credit-card-benefits skill (about 15 minutes)

1. Log in to your card's website and open every benefit detail page ("See benefit", "Terms", "Guide to Benefits"). Summary pages don't have the numbers.
2. In Claude, paste the SKILL.md template, then paste the benefit pages a few at a time.
3. Use this prompt:

> Fill in this skill template using only the benefit pages I pasted. Keep every limit, exclusion and claim deadline. If a number isn't in the pages, write CHECK instead of guessing. Don't include any card numbers or account details.

4. Save it as a skill: ask Claude to save it for you, or add it in the Skills section of Claude's settings.
5. Use it: type /credit-card-benefits followed by your question.
6. When your card's terms change, paste the new pages and ask Claude to update the skill.
