#!/usr/bin/env python3
"""
Google Workspace 自动采集器

输入同事的姓名或邮箱，自动：
  1. 在 Gmail 中搜索与该用户相关的邮件（发件人或收件人）
  2. 在 Google Drive 中搜索该用户创建或修改过的文档
  3. 输出统一格式，直接进 create-colleague 分析流程

前置：
  python3 google_auto_collector.py --setup   # OAuth2 授权（一次性）

用法：
  python3 google_auto_collector.py --name "张三" --email "zhangsan@company.com" --output-dir ./knowledge/zhangsan
"""

from __future__ import annotations

import os
import json
import sys
import argparse
from pathlib import Path
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError

# ─── 常量 ──────────────────────────────────────────────────────────────────────

# 如果修改了这些 SCOPES，请删除已保存的 token.json
SCOPES = [
    'https://www.googleapis.com/auth/gmail.readonly',
    'https://www.googleapis.com/auth/drive.metadata.readonly',
    'https://www.googleapis.com/auth/drive.readonly'
]

CONFIG_DIR = Path.home() / ".colleague-skill"
TOKEN_PATH = CONFIG_DIR / "google_token.json"
CLIENT_SECRET_PATH = CONFIG_DIR / "google_client_secret.json"

# ─── 授权管理 ──────────────────────────────────────────────────────────────────

def get_credentials():
    creds = None
    if TOKEN_PATH.exists():
        creds = Credentials.from_authorized_user_file(str(TOKEN_PATH), SCOPES)
    
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            if not CLIENT_SECRET_PATH.exists():
                print(f"错误：未找到 Google Client Secret 文件：{CLIENT_SECRET_PATH}")
                print("请在 Google Cloud Console 创建 OAuth 2.0 客户端 ID，并下载 JSON 文件至上述路径。")
                sys.exit(1)
            
            flow = InstalledAppFlow.from_client_secrets_file(
                str(CLIENT_SECRET_PATH), SCOPES)
            creds = flow.run_local_server(port=0)
        
        CONFIG_DIR.mkdir(parents=True, exist_ok=True)
        with open(TOKEN_PATH, 'w') as token:
            token.write(creds.to_json())
    
    return creds

# ─── Gmail 采集 ────────────────────────────────────────────────────────────────

def collect_gmail(service, query, limit=100):
    print(f"正在搜索 Gmail: {query}...")
    results = service.users().messages().list(userId='me', q=query, maxResults=limit).execute()
    messages = results.get('messages', [])
    
    output = []
    for msg_info in messages:
        msg = service.users().messages().get(userId='me', id=msg_info['id'], format='full').execute()
        headers = msg['payload']['headers']
        subject = next((h['value'] for h in headers if h['name'].lower() == 'subject'), "无主题")
        date = next((h['value'] for h in headers if h['name'].lower() == 'date'), "未知日期")
        snippet = msg.get('snippet', '')
        
        output.append(f"Date: {date}\nSubject: {subject}\nSnippet: {snippet}\n{'-'*40}")
    
    return "\n".join(output)

# ─── Drive 采集 ────────────────────────────────────────────────────────────────

def collect_drive(service, name, email, limit=20):
    # 搜索该用户作为所有者或修改者的文档
    # 注意：Drive API 搜索语法有限，这里主要靠 query 匹配
    query = f"mimeType = 'application/vnd.google-apps.document' and (fullText contains '{name}' or fullText contains '{email}')"
    print(f"正在搜索 Google Drive: {query}...")
    
    results = service.files().list(
        q=query, pageSize=limit, fields="files(id, name, mimeType, modifiedTime)").execute()
    items = results.get('files', [])
    
    output = []
    for item in items:
        file_name = item['name']
        modified_time = item['modifiedTime']
        file_id = item['id']
        
        # 尝试读取文档内容（如果是 Google Docs）
        content = ""
        if item['mimeType'] == 'application/vnd.google-apps.document':
            try:
                # 这里需要 docs service
                pass # 简化版本，仅记录元数据
            except:
                pass
        
        output.append(f"File: {file_name}\nModified: {modified_time}\nID: {file_id}\n{'-'*40}")
    
    return "\n".join(output)

# ─── 主函数 ──────────────────────────────────────────────────────────────────

def main():
    parser = argparse.ArgumentParser(description="Google Workspace 数据采集器")
    parser.add_argument("--setup", action="store_true", help="进行 OAuth 授权配置")
    parser.add_argument("--name", help="同事姓名")
    parser.add_argument("--email", help="同事邮箱")
    parser.add_argument("--output-dir", help="输出目录")
    parser.add_argument("--gmail-limit", type=int, default=50, help="Gmail 采集上限")
    parser.add_argument("--drive-limit", type=int, default=20, help="Drive 采集上限")
    
    args = parser.parse_args()
    
    if args.setup:
        get_credentials()
        print("Google OAuth 授权成功！")
        return

    if not args.name and not args.email:
        parser.error("必须提供 --name 或 --email")
    
    if not args.output_dir:
        parser.error("必须提供 --output-dir")

    creds = get_credentials()
    gmail_service = build('gmail', 'v1', credentials=creds)
    drive_service = build('drive', 'v3', credentials=creds)
    
    output_path = Path(args.output_dir)
    output_path.mkdir(parents=True, exist_ok=True)
    
    # 1. 采集 Gmail
    query = f"from:{args.email} OR to:{args.email}" if args.email else args.name
    gmail_content = collect_gmail(gmail_service, query, args.gmail_limit)
    (output_path / "gmail.txt").write_text(gmail_content)
    
    # 2. 采集 Drive
    drive_content = collect_drive(drive_service, args.name or "", args.email or "", args.drive_limit)
    (output_path / "google_drive.txt").write_text(drive_content)
    
    print(f"采集完成！结果已保存至 {args.output_dir}")

if __name__ == "__main__":
    main()
