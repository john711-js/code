import json
import boto3
import os
from urllib.parse import parse_qs
import urllib
import boto3
import uuid
from datetime import datetime

# 現在時刻を取得（日本時間）
now = datetime.now().strftime('%Y-%m-%d %H:%M:%S')

# DynamoDB設定
dynamodb = boto3.resource('dynamodb', region_name='ap-northeast-1')
# answertable = dynamodb.Table('webd-quiz-no1') 

table_map = {
    "dai1mon": "webd-quiz-no1",
    "dai2mon": "webd-quiz-no2",
    "dai3mon": "webd-quiz-no3",
    "dai4mon": "webd-quiz-no4",
    "dai5mon": "webd-quiz-no5"
}

def lambda_handler(event, context):

    print("Received event:", event)

    try:
        # JSON形式のbodyを辞書に変換
        data = json.loads(event['body'])

        # テーブル名を取得
        quizNo = data.get('quizNo', '')
        answertable = dynamodb.Table(table_map[quizNo])

        # answerとteamを取得
        answer = data.get('answer', '')
        team = data.get('team', '')

        print(f"answer: {answer}, team: {team}")
        
        # DynamoDBにアンケート結果を登録
        answertable.put_item(
            Item={
                'id': str(uuid.uuid4()),  # 一意なIDを生成
                'timestamp': now,
                'team': team,
                'answer': answer
            }
        )
        result = {'statusCode': 200, 'body': 'OK'}
        print(result)
        return {
        "statusCode": 200,
        "headers": {
            "Access-Control-Allow-Origin": "http://kk-wed-quiz-1115.s3-website-ap-northeast-1.amazonaws.com",
            "Access-Control-Allow-Headers": "Content-Type",
            "Access-Control-Allow-Methods": "OPTIONS,POST"
        },
        "body": json.dumps({
            "message": "回答を受け取りました",
            "status": "success"
        })
    }

    # 例外処理
    except Exception as e:
        print(e)
        result = {'statusCode': 400, 'body': 'NG'}
        print(result)
        return result
        raise e


        
    # API Gatewayから渡されたパラメータのBody部分を取得
    # param = urllib.parse.parse_qs(event['body'])

    # 各項目をパラメータから取得
    # timestamp = param['timestamp'][0]
    # answer = param['answer'][0]
    # team = param['team'][0]

        # クエリパラメータ（API Gatewayテスト時）
        # if event.get('queryStringParameters'):
        #    answer = event['queryStringParameters'].get('answer', '')
        #    team = event['queryStringParameters'].get('team', '')

        # elif event.get('body'):
            # API Gatewayから渡されたパラメータのBody部分を取得
        #    param = urllib.parse.parse_qs(event['body'])

            # 各項目をパラメータから取得
        #    answer = param['answer'][0]
        #   team = param['team'][0]

        # answer = data.get('answer')
        # team = data.get('team')