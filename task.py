from inspect_ai import Task, task
from inspect_ai.dataset import Sample, hf_dataset
from inspect_ai.solver import multiple_choice
from inspect_ai.scorer import choice


def record_to_sample(record):
    # MMLU's "answer" field is an index (0-3); convert to a letter (A-D)
    return Sample(
        input=record["question"],
        choices=record["choices"],
        target=chr(ord("A") + int(record["answer"])),
    )


@task
def college_biology_mcq():
    dataset = hf_dataset(
        path="cais/mmlu",
        name="college_biology",
        split="test",
        sample_fields=record_to_sample,
    )

    return Task(
        dataset=dataset,
        solver=multiple_choice(),
        scorer=choice(),
    )
