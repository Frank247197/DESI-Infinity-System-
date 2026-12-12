from atlas_workspace.knowledge.tts_synthesizer import AtlasTTSSynthesizer


def test_synthesizer_defaults():
    synth = AtlasTTSSynthesizer()
    assert synth.version == "v6.2.0"
