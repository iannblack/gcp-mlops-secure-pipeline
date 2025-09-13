#!/bin/bash
set -euo pipefail

PROJECT_ID=<your-project>
REGION=us-central1
REPO=mlops-secure
SA_CI=sa-ci@${PROJECT_ID}.iam.gserviceaccount.com
SA_TRAIN=sa-train@${PROJECT_ID}.iam.gserviceaccount.com
SA_SERVE=sa-serve@${PROJECT_ID}.iam.gserviceaccount.com

# Create Service Accounts
gcloud iam service-accounts create sa-ci --display-name="CI" || true
gcloud iam service-accounts create sa-train --display-name="Vertex Train" || true
gcloud iam service-accounts create sa-serve --display-name="Vertex Serve" || true

# Minimal roles (tighten as needed)
gcloud projects add-iam-policy-binding $PROJECT_ID       --member=serviceAccount:$SA_CI       --role=roles/artifactregistry.writer

gcloud projects add-iam-policy-binding $PROJECT_ID       --member=serviceAccount:$SA_TRAIN       --role=roles/aiplatform.user

gcloud projects add-iam-policy-binding $PROJECT_ID       --member=serviceAccount:$SA_SERVE       --role=roles/aiplatform.admin

# Artifact Registry
gcloud artifacts repositories create $REPO --repository-format=docker       --location=$REGION --description="ML images" || true

# Buckets (raw, curated)
for b in raw curated; do
  gsutil mb -p $PROJECT_ID -l $REGION gs://$PROJECT_ID-ml-$b/ || true
  gsutil uniformbucketlevelaccess set on gs://$PROJECT_ID-ml-$b
done
