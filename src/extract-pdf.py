import boto3

def extract_text_from_pdf(file_path):
    client = boto3.client('textract', region_name='us-east-1')

    # with open(file_path, 'rb') as file:
    #     response = client.analyze_document(
    #         Document={'Bytes': file.read()},
    #         FeatureTypes=["FORMS"]  # or ["TABLES"]
    #     )
    with open(file_path, 'rb') as file:
        response = client.detect_document_text(
            Document={'Bytes': file.read()}
        )

    lines = []
    for block in response['Blocks']:
        if block['BlockType'] == 'LINE':
            lines.append(block['Text'])

    return "\n".join(lines)

if __name__ == "__main__":
    pdf_path = "src/pdfs/Amazon-Textract-Pdf.pdf"
    extracted_text = extract_text_from_pdf(pdf_path)
    print("Extracted Text:\n", extracted_text)
