from antimicrobial.data.amr_datamodule import IsolateRecord
from antimicrobial.evaluation.clinical_metrics import very_major_error_rate
from antimicrobial.models.amr_classifier import AMRBaselinePredictor, AMRModelConfig
from antimicrobial.utils.reproducibility import set_deterministic_seed


def test_isolate_and_vme() -> None:
    set_deterministic_seed(42)
    rec = IsolateRecord(
        isolate_id="ERR0001",
        species="Mycobacterium tuberculosis",
        drug="Rifampicin",
        phenotype="R",
        mic_mg_l=4.0,
    )
    assert rec.phenotype == "R"
    model = AMRBaselinePredictor(AMRModelConfig())
    assert model.resistance_probability(0.85) == 0.85
    assert very_major_error_rate([1, 0, 1], [1, 1, 0]) == 0.5
