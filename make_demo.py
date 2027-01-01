"""Create a deterministic demo dataset without accessing SSAFY files."""
import json
from pathlib import Path
from random import Random

FIELDS = {
    "IT": "백엔드 개발자", "제조": "생산 관리자", "금융": "신용 분석가",
    "게임": "게임 기획자", "건설": "건축 설계사", "항공": "운항 관리사",
    "콘텐츠": "영상 편집자", "교육": "교육 과정 기획자",
}


def generate():
    rng = Random(11)
    fields = list(FIELDS)
    for _ in range(1000):
        field = rng.choices(fields, weights=[8, 7, 6, 5, 4, 3, 2, 1])[0]
        years = rng.randrange(13)
        yield {
            "company_name": f"예시 {field} {rng.randrange(1, 6)}사",
            "industry": field,
            "job_title": FIELDS[field],
            "annual_salary_krw": rng.randint(32000000, 72000000) + years * 3500000,
            "required_experience_years": years,
            "applicant_count": rng.randrange(1, 301),
        }


if __name__ == "__main__":
    output = Path(__file__).with_name("demo.jsonl")
    if output.exists():
        raise SystemExit("demo.jsonl 파일이 이미 있습니다. 기존 파일을 사용하세요.")
    with output.open("x", encoding="utf-8") as stream:
        for row in generate():
            print(json.dumps(row, ensure_ascii=False), file=stream)
