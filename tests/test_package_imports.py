def test_vision_package_imports():
    from vision.contracts import Frame, Detection, InferenceResult
    from vision.data_ingestion import DataIngestion, RTSPIngestion
    from vision.image_preprocessor import ImagePreprocessor
    from vision.model_inference_engine import ModelInferenceEngine
    from vision.alert_logger import AlertLogger
    from vision.pipeline import VisionPipeline

    assert Frame and Detection and InferenceResult
    assert DataIngestion and RTSPIngestion and ImagePreprocessor
    assert ModelInferenceEngine and AlertLogger and VisionPipeline
