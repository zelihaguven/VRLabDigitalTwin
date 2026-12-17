using System.Collections;
using UnityEngine;
using UnityEngine.XR.Interaction.Toolkit.Interactables;
using UnityEngine.XR.Interaction.Toolkit.Interactors;

// A part the user can grab (PRD stage 5). If it is let go anywhere but a socket,
// PartReleased is raised with an empty socket id and the part goes back to where it started.
[RequireComponent(typeof(XRGrabInteractable))]
public class PartGrabbable : MonoBehaviour
{
    [SerializeField] string partId = "part_main";
    public string PartId => partId;

    XRGrabInteractable grab;
    Rigidbody body;
    Vector3 startPos;
    Quaternion startRot;

    void Awake()
    {
        grab = GetComponent<XRGrabInteractable>();
        body = GetComponent<Rigidbody>();
        startPos = transform.position;
        startRot = transform.rotation;
        grab.selectExited.AddListener(args =>
        {
            if (!(args.interactorObject is XRSocketInteractor)) StartCoroutine(CheckDropped());
        });
    }

    IEnumerator CheckDropped()
    {
        // Give a socket a moment to take the part.
        yield return new WaitForSeconds(0.25f);
        if (grab.isSelected) yield break;
        TrainingEvents.RaisePartReleased(partId, "");
        ReturnToStart();
    }

    public void ReturnToStart()
    {
        if (body != null)
        {
            body.linearVelocity = Vector3.zero;
            body.angularVelocity = Vector3.zero;
        }
        transform.SetPositionAndRotation(startPos, startRot);
    }
}
