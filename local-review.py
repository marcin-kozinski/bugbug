import asyncio
from pathlib import Path

from bugbug.tools.code_review import CodeReviewTool
from bugbug.tools.core.platforms.phabricator import PhabricatorPatch
from bugbug.tools.suggestion_filtering import SuggestionFilteringTool


async def main():
    tool = CodeReviewTool.create(
        review_comments_db=None,
        suggestion_filterer=SuggestionFilteringTool.create(
            suggestions_feedback_db=None,
        ),
    )

    patch = PhabricatorPatch(revision_id=347337, diff_id=1460244)
    await patch.load()

    initial_prompt = Path("initial-prompt.txt").read_text(encoding="utf-8")

    result = await tool.generate_review_comments_from_prompt(patch, initial_prompt)
    print(result.model_dump_json(indent=2))


asyncio.run(main())
