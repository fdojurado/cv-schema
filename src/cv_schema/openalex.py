"""Citation metrics from OpenAlex (https://openalex.org).

OpenAlex is a free, open scholarly index with an official API. It is used as a
fallback when Google Scholar can't be scraped (Google blocks CI runners), and as a
second, verifiable source of citation counts. Counts are usually lower than
Google Scholar's because OpenAlex indexes fewer sources.
"""

from datetime import datetime
from typing import Optional

from pydantic import BaseModel, ConfigDict, Field


class OpenAlexWork(BaseModel):
    openalex_id: str
    # Bare, lowercase DOI ("10.1109/jsyst.2024.3371429"), used to match CV publications.
    doi: Optional[str] = None
    title: str
    publication_year: Optional[int] = None
    type: Optional[str] = None
    cited_by_count: int = 0
    counts_by_year: dict[int, int] = Field(default_factory=dict)

    model_config = ConfigDict(extra="forbid", validate_assignment=True)


class OpenAlexAuthor(BaseModel):
    openalex_id: str
    orcid: Optional[str] = None
    display_name: str
    works_count: int = 0
    cited_by_count: int = 0
    h_index: int = 0
    i10_index: int = 0
    counts_by_year: dict[int, int] = Field(default_factory=dict)
    works: list[OpenAlexWork] = Field(default_factory=list)
    # When scholar-sync fetched the data, and when OpenAlex last updated the author.
    fetched_at: datetime
    source_updated_at: Optional[datetime] = None

    model_config = ConfigDict(extra="forbid", validate_assignment=True)
