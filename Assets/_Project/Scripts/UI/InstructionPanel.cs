using UnityEngine;
using UnityEngine.UI;

// Instruction panel (PRD): current step, error count and warnings.
public class InstructionPanel : MonoBehaviour
{
    [SerializeField] TrainingManager manager;
    [SerializeField] GameObject content;
    [SerializeField] Text stepText;
    [SerializeField] Text errorText;
    [SerializeField] Text warningText;
    [SerializeField] float warningSeconds = 3f;

    int errors;
    float warningUntil;

    void Awake() => content.SetActive(false);

    void OnEnable()
    {
        TrainingEvents.ModeSelected += OnModeSelected;
        TrainingEvents.StepChanged += OnStepChanged;
        TrainingEvents.ActionRejected += OnRejected;
        TrainingEvents.TrainingFinished += OnFinished;
    }

    void OnDisable()
    {
        TrainingEvents.ModeSelected -= OnModeSelected;
        TrainingEvents.StepChanged -= OnStepChanged;
        TrainingEvents.ActionRejected -= OnRejected;
        TrainingEvents.TrainingFinished -= OnFinished;
    }

    void Update()
    {
        if (warningText.text.Length > 0 && Time.time > warningUntil) warningText.text = "";
    }

    void OnModeSelected(string mode)
    {
        content.SetActive(mode == "training");
        errors = 0;
        errorText.text = "Hata: 0";
        warningText.text = "";
    }

    void OnStepChanged(int index, string instruction)
    {
        stepText.text = $"Adım {index + 1} / {manager.StepCount}\n{instruction}";
        warningText.text = "";
    }

    void OnRejected(string reason)
    {
        errors++;
        errorText.text = $"Hata: {errors}";
        warningText.text = "Uyarı: " + reason;
        warningUntil = Time.time + warningSeconds;
    }

    void OnFinished(bool success, int errorCount, float seconds) => content.SetActive(false);
}
