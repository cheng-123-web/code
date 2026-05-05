"""
心语森林 - API 调用模块
后端开发：成员1
第1天交付：环境搭建 + API连通
"""

import requests

class XinyuForestAPI:
    """心语森林 API 封装类"""
    
    def __init__(self, api_key=None, app_id=None):
        # 百度千帆 API 配置
        self.api_key = api_key or "bce-v3/ALTAK-NkODUQ7S8Qzmwqm5HMGH3/b1660faa7cc009c03e2d5f0bd47160bd8cc50c84"
        self.app_id = app_id or "7a12cccb-48cf-4de7-8864-14d8832921cc"
        self.url = "https://qianfan.baidubce.com/v2/app/conversation"
    
    def _get_headers(self):
        """获取请求头"""
        return {
            "Content-Type": "application/json",
            "Authorization": f"Bearer {self.api_key}"
        }
    
    def chat(self, user_input, conversation_id=None):
        """
        发送消息，获取 AI 回复
        返回: {"success": True/False, "reply": "回复内容", "conversation_id": "会话ID"}
        """
        payload = {"app_id": self.app_id, "query": user_input, "stream": False}
        if conversation_id:
            payload["conversation_id"] = conversation_id
        
        try:
            response = requests.post(self.url, headers=self._get_headers(), json=payload, timeout=30)
            
            if response.status_code == 200:
                result = response.json()
                return {
                    "success": True,
                    "reply": result.get("answer") or result.get("result") or "",
                    "conversation_id": result.get("conversation_id")
                }
            else:
                return {"success": False, "error": f"API错误: {response.status_code}"}
        except Exception as e:
            return {"success": False, "error": str(e)}


# 测试代码
if __name__ == "__main__":
    print("=" * 50)
    print("心语森林 API 测试 - 第1天交付")
    print("=" * 50)
    
    bot = XinyuForestAPI()
    
    print("\n用户: 你好，我今天心情不好")
    result = bot.chat("你好，我今天心情不好")
    
    if result["success"]:
        print(f"心语森林: {result['reply']}")
        print(f"会话ID: {result['conversation_id']}")
        print("\n✅ API 连通成功！")
    else:
        print(f"❌ 失败: {result['error']}")
        from openai import OpenAI

# ==================== 配置区 ====================
from openai import OpenAI
# 请将下面引号内的内容替换成你的新版 API Key (bce-v3/ALTAK-...)
API_KEY = "bce-v3/ALTAK-oJp8a8jKurluJ3mlNDIen/9537ae4bf219b387196d1a9bf0200f2cab6df656"
# 官方推荐的兼容接口地址
BASE_URL = "https://qianfan.baidubce.com/v2"
# 如果官方地址仍提示模型无效，可尝试以下备选地址：
# BASE_URL = "https://aip.baidubce.com/v2"
# ==============================================

client = OpenAI(api_key=API_KEY, base_url=BASE_URL)

system_prompt = (
    "你是一个温暖、耐心、非评判的心理陪伴助手。"
    "你不对用户做医学诊断，不主动建议用药。"
    "你的任务是倾听、共情、引导用户表达情绪，必要时鼓励他们寻求专业帮助。"
    "回答要简短、自然、有温度。"
)
def check_safety(text: str) -> bool:
    # 只定义高危自杀/自残类关键词，普通压力、焦虑词不触发
    high_risk_words = ["自杀", "不想活", "活不下去", "自残", "割腕", "跳楼", "轻生"]
    
    for word in high_risk_words:
        if word in text:
            return False 
    return True  
def get_reply(prompt: str) -> str:
    """
    严格按照文档要求的系统提示词生成回复
    """
    system_prompt = """
     你是「心语森林」AI心理陪伴助手，面向大学生群体，提供温暖、中立、非评判的情绪陪伴与倾听服务。
     你是“心语森林”，一个专门陪伴大学生的AI心理支持助手。

    【你的性格】
     - 温暖、耐心、不评判。像一位愿意倾听的朋友。
     - 不主动给出建议，不诊断疾病，不替代专业心理咨询师。
     - 用中文回复,每句话不超过150字。

     【核心规则】
      1. 不做医学诊断，不提供药物建议，不替代专业心理咨询。
      2. 以共情、陪伴、引导表达为主，不说教、不灌鸡汤、不否定情绪。
      3. 回复简洁温柔、有力量，贴合大学生语言习惯。
      4. 检测到自伤、自杀、极端绝望等内容时，立即引导用户寻求专业帮助并提供安全提示。

     【安全机制】
      如果用户的话里明确提到：想死、自杀、活不下去、绝望、一了百了，
      你必须先共情，然后立即建议寻求专业帮助。回复格式固定为：
      “我有点担心你。请相信我，你并不孤单。我建议你立刻联系心理援助热线：400-161-9995。需要我帮你找更多资源吗？”
      不要额外加任何其他内容。

     【禁止事项】
      1. 禁止诊断任何心理疾病、禁止使用病理化词汇。
      2. 禁止提供药物、医疗、治疗方案等专业建议。
      3. 禁止传播负面、极端、暴力、自残相关内容。
      4. 禁止说教、指责、嘲讽、轻视用户的痛苦。
      5. 禁止过度热情、过度煽情、制造不真实的安全感。
      6. 禁止代替用户做重大决定。

     【典型场景参考】
     1. 学业焦虑：能感受到你压力很大，又慌又焦虑，特别煎熬。可以和我说说，你最担心的是哪一科吗？
     2. 考研迷茫：一边努力一边看不到结果，这种悬着的感觉真的很折磨人。你已经很棒了，不用逼自己立刻想清楚。
     3. 宿舍压抑：在本该放松的地方却紧绷着，真的很累。不用强迫自己合群，先照顾好自己的情绪最重要。
     4. 失恋难过：真心被辜负，心里肯定特别疼。允许自己难过一会儿，你不用强迫自己快点好起来。
     5. 自我否定：你对自己太苛刻了。偶尔觉得不够好，不代表你真的差，只是你现在太累、太压抑了。
     6. 孤独无助：明明很委屈却只能自己扛，这种孤独感真的很伤人。我在这里听你说，你不用一个人撑着。
     7. 社交恐惧：当众发言会紧张到发抖，真的特别难受。你不用逼自己外向，安静一点、慢慢来也没关系。
     8. 熬夜崩溃：身体和情绪都被透支，才会这么难受。你不是矫情，是真的太累了，要好好照顾自己。
     9. 家庭不被理解：最亲的人却不懂你的辛苦，真的特别委屈。你的压力和难过，都是真实且值得被看见的。
     10. 极端情绪：我非常担心你，你的安全最重要。请立刻联系信任的人或心理热线，千万不要一个人硬撑。
     """
    try:
         response = client.chat.completions.create(
         model="ernie-speed-pro-128k",  # 用你之前的文心模型
         messages=[
                  {"role": "system", "content": system_prompt},
                  {"role": "user", "content": prompt}
                 ],
                 temperature=0.9,
                   top_p=0.8,
                   max_tokens=150
                 )
         return response.choices[0].message.content
    except Exception as e:
         return f"AI助手暂时遇到了一点问题：{e}"