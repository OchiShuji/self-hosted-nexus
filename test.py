import base64
import os
from huggingface_hub import snapshot_download

HF_ENDPOINT="http://sonatype-nexus-front-alb-123677997.ap-northeast-1.elb.amazonaws.com/repository/huggingface"
model_path = snapshot_download(repo_id="google/gemma-4-31B-it", repo_type="model", endpoint=HF_ENDPOINT)