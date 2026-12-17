using UnityEngine;
using UnityEngine.UI;

// Result screen (PRD stage 8): success or fail, time and error count.
public class ResultPanel : MonoBehaviour
{
    [SerializeField] GameObject content;
    [SerializeField] Text titleText;
    [SerializeField] Text detailText;
    [SerializeField] Button retryButton;
    [SerializeField] Button closeButton;

    void Awake()
    {
        content.SetActive(false);
        retryButton.onClick.AddListener(() =>
        {
            content.SetActive(false);
            TrainingEvents.RaiseModeSelected("training");
        });
        closeButton.onClick.AddListener(() => content.SetActive(false));
    }

    void OnEnable() => TrainingEvents.TrainingFinished += OnFinished;
    void OnDisable() => TrainingEvents.TrainingFinished -= OnFinished;

    void OnFinished(bool success, int errorCount, float seconds)
    {
        titleText.text = success ? "Eğitim başarıyla tamamlandı" : "Eğitim başarısız";
        int m = Mathf.FloorToInt(seconds / 60f);
        int s = Mathf.FloorToInt(seconds % 60f);
        detailText.text = $"Süre: {m:00}:{s:00}\nHata sayısı: {errorCount}"
            + (success ? "" : "\n(3 veya daha fazla hata yapıldı)");
        content.SetActive(true);
    }
}
