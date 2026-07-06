import click
import re
import json
import time
import arxiv
from pathlib import Path
from typing import List, Dict, Any, Optional
from prcli.utils import get_config, ensure_dir
from prcli.htmlgen import generate_reader_html

# PDF 处理
try:
    import pdfplumber
    PDF_AVAILABLE = True
except ImportError:
    PDF_AVAILABLE = False

# 翻译服务
try:
    from deep_translator import MicrosoftTranslator
    TRANSLATOR_AVAILABLE = True
except ImportError:
    TRANSLATOR_AVAILABLE = False

# 学术词汇表
ACADEMIC_VOCAB = {
    # 计算机科学
    "algorithm": "算法",
    "api": "应用程序接口",
    "application programming interface": "应用程序接口",
    "architecture": "架构",
    "array": "数组",
    "asynchronous": "异步",
    "bandwidth": "带宽",
    "bit": "比特",
    "boolean": "布尔",
    "buffer": "缓冲区",
    "bug": "漏洞",
    "byte": "字节",
    "cache": "缓存",
    "character": "字符",
    "class": "类",
    "cloud computing": "云计算",
    "code": "代码",
    "compiler": "编译器",
    "computer": "计算机",
    "concurrency": "并发",
    "conditional": "条件语句",
    "constant": "常量",
    "container": "容器",
    "containerization": "容器化",
    "context switch": "上下文切换",
    "control flow": "控制流",
    "cpu": "中央处理器",
    "central processing unit": "中央处理器",
    "database": "数据库",
    "data structure": "数据结构",
    "debug": "调试",
    "decimal": "十进制",
    "deployment": "部署",
    "design pattern": "设计模式",
    "device": "设备",
    "dictionary": "字典",
    "distributed system": "分布式系统",
    "dns": "域名系统",
    "domain name system": "域名系统",
    "double": "双精度",
    "driver": "驱动程序",
    "encapsulation": "封装",
    "exception": "异常",
    "file": "文件",
    "firewall": "防火墙",
    "float": "浮点数",
    "framework": "框架",
    "function": "函数",
    "garbage collection": "垃圾回收",
    "git": "Git",
    "github": "GitHub",
    "gui": "图形用户界面",
    "graphical user interface": "图形用户界面",
    "hardware": "硬件",
    "hash": "哈希",
    "header": "头文件",
    "heap": "堆",
    "high-level language": "高级语言",
    "html": "超文本标记语言",
    "hypertext markup language": "超文本标记语言",
    "http": "超文本传输协议",
    "hypertext transfer protocol": "超文本传输协议",
    "https": "安全超文本传输协议",
    "hypertext transfer protocol secure": "安全超文本传输协议",
    "identifier": "标识符",
    "ide": "集成开发环境",
    "integrated development environment": "集成开发环境",
    "inheritance": "继承",
    "integer": "整数",
    "interface": "接口",
    "interpreter": "解释器",
    "intranet": "内部网",
    "ip address": "IP地址",
    "internet protocol address": "IP地址",
    "iteration": "迭代",
    "json": "JavaScript对象表示法",
    "kernel": "内核",
    "keyboard": "键盘",
    "language": "语言",
    "latency": "延迟",
    "library": "库",
    "linked list": "链表",
    "linux": "Linux",
    "list": "列表",
    "loop": "循环",
    "low-level language": "低级语言",
    "machine code": "机器码",
    "machine learning": "机器学习",
    "mac": "消息认证码",
    "mainframe": "大型机",
    "malware": "恶意软件",
    "memory": "内存",
    "menu": "菜单",
    "method": "方法",
    "microservices": "微服务",
    "middleware": "中间件",
    "modem": "调制解调器",
    "monitor": "显示器",
    "motherboard": "主板",
    "mouse": "鼠标",
    "network": "网络",
    "node": "节点",
    "null": "空值",
    "number": "数字",
    "object": "对象",
    "object-oriented": "面向对象",
    "oop": "面向对象编程",
    "object-oriented programming": "面向对象编程",
    "operating system": "操作系统",
    "operator": "运算符",
    "package": "包",
    "parameter": "参数",
    "password": "密码",
    "path": "路径",
    "performance": "性能",
    "permission": "权限",
    "phishing": "钓鱼",
    "pixel": "像素",
    "platform": "平台",
    "pointer": "指针",
    "polymorphism": "多态",
    "port": "端口",
    "procedure": "过程",
    "program": "程序",
    "programming": "编程",
    "protocol": "协议",
    "proxy": "代理",
    "pseudocode": "伪代码",
    "public key": "公钥",
    "python": "Python",
    "queue": "队列",
    "ram": "随机存取存储器",
    "random access memory": "随机存取存储器",
    "recursion": "递归",
    "registry": "注册表",
    "repository": "仓库",
    "return": "返回",
    "ring": "环",
    "router": "路由器",
    "rpc": "远程过程调用",
    "remote procedure call": "远程过程调用",
    "runtime": "运行时",
    "safe mode": "安全模式",
    "sanitization": "消毒",
    "scalability": "可扩展性",
    "script": "脚本",
    "sdk": "软件开发工具包",
    "software development kit": "软件开发工具包",
    "search engine": "搜索引擎",
    "security": "安全",
    "server": "服务器",
    "service": "服务",
    "session": "会话",
    "set": "集合",
    "shell": "外壳",
    "short integer": "短整型",
    "signed integer": "有符号整数",
    "simulation": "模拟",
    "single sign-on": "单点登录",
    "sso": "单点登录",
    "six sigma": "六西格玛",
    "smtp": "简单邮件传输协议",
    "simple mail transfer protocol": "简单邮件传输协议",
    "sniffing": "嗅探",
    "social engineering": "社会工程学",
    "socket": "套接字",
    "software": "软件",
    "sound card": "声卡",
    "source code": "源代码",
    "spam": "垃圾邮件",
    "sparse matrix": "稀疏矩阵",
    "spatial data": "空间数据",
    "speaker": "扬声器",
    "sql": "结构化查询语言",
    "structured query language": "结构化查询语言",
    "ssh": "安全外壳协议",
    "secure shell": "安全外壳协议",
    "stack": "栈",
    "standard deviation": "标准差",
    "standard library": "标准库",
    "statement": "语句",
    "static": "静态",
    "storage": "存储",
    "string": "字符串",
    "struct": "结构体",
    "style guide": "风格指南",
    "subclass": "子类",
    "subnetwork": "子网",
    "subprogram": "子程序",
    "subroutine": "子程序",
    "superclass": "超类",
    "super key": "超键",
    "superuser": "超级用户",
    "support vector machine": "支持向量机",
    "svm": "支持向量机",
    "swap file": "交换文件",
    "switch": "交换机",
    "symbol": "符号",
    "syntax": "语法",
    "syntax error": "语法错误",
    "system software": "系统软件",
    "table": "表",
    "tableau": "表格",
    "tag": "标签",
    "tape": "磁带",
    "task": "任务",
    "tcp": "传输控制协议",
    "transmission control protocol": "传输控制协议",
    "telecommunications": "电信",
    "telnet": "远程登录",
    "template": "模板",
    "terminal": "终端",
    "testing": "测试",
    "thread": "线程",
    "threshold": "阈值",
    "throughput": "吞吐量",
    "time complexity": "时间复杂度",
    "timeout": "超时",
    "token": "令牌",
    "tool": "工具",
    "topology": "拓扑",
    "touchscreen": "触摸屏",
    "traceability": "可追溯性",
    "trackball": "轨迹球",
    "transaction": "事务",
    "transistor": "晶体管",
    "translation lookaside buffer": "翻译后备缓冲区",
    "tlb": "翻译后备缓冲区",
    "tree": "树",
    "triple des": "三重数据加密标准",
    "troubleshooting": "故障排除",
    "tuple": "元组",
    "turnaround time": "周转时间",
    "twisted pair": "双绞线",
    "two-factor authentication": "双因素认证",
    "type conversion": "类型转换",
    "type inference": "类型推断",
    "type theory": "类型论",
    "typing": "类型",
    "uac": "用户账户控制",
    "user account control": "用户账户控制",
    "udp": "用户数据报协议",
    "user datagram protocol": "用户数据报协议",
    "ui": "用户界面",
    "user interface": "用户界面",
    "unicode": "统一码",
    "unification": "合一",
    "uniform resource locator": "统一资源定位符",
    "url": "统一资源定位符",
    "uniform resource identifier": "统一资源标识符",
    "uri": "统一资源标识符",
    "union": "联合",
    "unique constraint": "唯一约束",
    "unix": "Unix",
    "unpacking": "解包",
    "unsigned integer": "无符号整数",
    "upgrade": "升级",
    "upload": "上传",
    "usb": "通用串行总线",
    "universal serial bus": "通用串行总线",
    "user": "用户",
    "user experience": "用户体验",
    "ux": "用户体验",
    "utility": "实用程序",
    "uuid": "通用唯一标识符",
    "universally unique identifier": "通用唯一标识符",
    "vague predicate": "模糊谓词",
    "validation": "验证",
    "value": "值",
    "vanilla": "原生",
    "variable": "变量",
    "vector": "向量",
    "version control": "版本控制",
    "vertical scaling": "垂直扩展",
    "vhdl": "高速集成电路硬件描述语言",
    "video card": "显卡",
    "virtual machine": "虚拟机",
    "vm": "虚拟机",
    "virtual reality": "虚拟现实",
    "vr": "虚拟现实",
    "virus": "病毒",
    "visual basic": "Visual Basic",
    "vlan": "虚拟局域网",
    "virtual local area network": "虚拟局域网",
    "void": "空",
    "volatile": "易失性",
    "volume": "卷",
    "vpn": "虚拟专用网络",
    "virtual private network": "虚拟专用网络",
    "wait state": "等待状态",
    "waterfall model": "瀑布模型",
    "web": "Web",
    "web browser": "网络浏览器",
    "web crawler": "网络爬虫",
    "web page": "网页",
    "web server": "网络服务器",
    "web service": "网络服务",
    "website": "网站",
    "weighted graph": "加权图",
    "while loop": "while循环",
    "white hat": "白帽",
    "white space": "空白",
    "whitelist": "白名单",
    "widget": "小部件",
    "wifi": "无线保真",
    "wildcard": "通配符",
    "win32": "Win32",
    "windows": "Windows",
    "wireless": "无线",
    "word processor": "文字处理器",
    "workflow": "工作流",
    "worker thread": "工作线程",
    "workstation": "工作站",
    "world wide web": "万维网",
    "www": "万维网",
    "worm": "蠕虫",
    "write operation": "写操作",
    "write protection": "写保护",
    "xml": "可扩展标记语言",
    "extensible markup language": "可扩展标记语言",
    "yaml": "YAML",
    "yank": "拉出",
    "zero-day": "零日",
    "zip": "压缩",
    "zombie": "僵尸",
    "zone": "区域",
    "zsh": "Zsh",
    # 密码学
    "aes": "高级加密标准",
    "advanced encryption standard": "高级加密标准",
    "blowfish": "Blowfish",
    "des": "数据加密标准",
    "data encryption standard": "数据加密标准",
    "rsa": "RSA",
    "elliptic curve cryptography": "椭圆曲线密码学",
    "ecc": "椭圆曲线密码学",
    "hash function": "哈希函数",
    "sha-1": "SHA-1",
    "sha-256": "SHA-256",
    "sha-512": "SHA-512",
    "md5": "MD5",
    "digital signature": "数字签名",
    "certificate authority": "证书颁发机构",
    "ca": "证书颁发机构",
    "public key infrastructure": "公钥基础设施",
    "pki": "公钥基础设施",
    "symmetric encryption": "对称加密",
    "asymmetric encryption": "非对称加密",
    "key exchange": "密钥交换",
    "diffie-hellman": "Diffie-Hellman",
    "man-in-the-middle attack": "中间人攻击",
    "mitm": "中间人攻击",
    "secure sockets layer": "安全套接字层",
    "ssl": "安全套接字层",
    "transport layer security": "传输层安全",
    "tls": "传输层安全",
    "zero-knowledge proof": "零知识证明",
    "zkp": "零知识证明",
    "secure multi-party computation": "安全多方计算",
    "mpc": "安全多方计算",
    "homomorphic encryption": "同态加密",
    "private information retrieval": "私人信息检索",
    "pir": "私人信息检索",
    "secret sharing": "秘密共享",
    "shamir's secret sharing": "Shamir秘密共享",
    "oblivious transfer": "不经意传输",
    "ot": "不经意传输",
    "garbled circuit": "混淆电路",
    "multiparty computation": "多方计算",
    "authentication": "认证",
    "authorization": "授权",
    "ciphertext": "密文",
    "plaintext": "明文",
    "key": "密钥",
    "nonce": "随机数",
    "salt": "盐",
    "initialization vector": "初始化向量",
    "iv": "初始化向量",
    "block cipher": "分组密码",
    "stream cipher": "流密码",
    "mode of operation": "工作模式",
    "ecb": "电子密码本",
    "cbc": "密码分组链接",
    "cfb": "密码反馈",
    "ofb": "输出反馈",
    "ctr": "计数器",
    "hmac": "哈希消息认证码",
    "message authentication code": "消息认证码",
    "mac": "消息认证码",
    "pseudorandom number generator": "伪随机数生成器",
    "prng": "伪随机数生成器",
    "random oracle": "随机预言机",
    "cryptanalysis": "密码分析",
    "cryptographic protocol": "密码协议",
    "commitment scheme": "承诺方案",
    "verifiable secret sharing": "可验证秘密共享",
    "vss": "可验证秘密共享",
    "multi-signature": "多重签名",
    "threshold cryptography": "门限密码学",
    "identity-based encryption": "基于身份的加密",
    "ibe": "基于身份的加密",
    "attribute-based encryption": "基于属性的加密",
    "abe": "基于属性的加密",
    "functional encryption": "功能加密",
    "fe": "功能加密",
    "searchable encryption": "可搜索加密",
    "obfuscation": "混淆",
    "indistinguishability obfuscation": "不可区分混淆",
    "io": "不可区分混淆",
    "post-quantum cryptography": "后量子密码学",
    "lattice-based cryptography": "基于格的密码学",
    "code-based cryptography": "基于编码的密码学",
    "multivariate cryptography": "多元密码学",
    "hash-based cryptography": "基于哈希的密码学",
    # AI/机器学习
    "ml": "机器学习",
    "deep learning": "深度学习",
    "dl": "深度学习",
    "neural network": "神经网络",
    "nn": "神经网络",
    "artificial intelligence": "人工智能",
    "ai": "人工智能",
    "supervised learning": "监督学习",
    "unsupervised learning": "无监督学习",
    "reinforcement learning": "强化学习",
    "rl": "强化学习",
    "semi-supervised learning": "半监督学习",
    "self-supervised learning": "自监督学习",
    "transfer learning": "迁移学习",
    "few-shot learning": "少样本学习",
    "one-shot learning": "单样本学习",
    "zero-shot learning": "零样本学习",
    "feature": "特征",
    "feature engineering": "特征工程",
    "label": "标签",
    "dataset": "数据集",
    "training set": "训练集",
    "validation set": "验证集",
    "test set": "测试集",
    "epoch": "轮次",
    "batch size": "批次大小",
    "learning rate": "学习率",
    "loss function": "损失函数",
    "cost function": "代价函数",
    "gradient descent": "梯度下降",
    "stochastic gradient descent": "随机梯度下降",
    "sgd": "随机梯度下降",
    "backpropagation": "反向传播",
    "optimizer": "优化器",
    "adam": "Adam",
    "rmsprop": "RMSprop",
    "momentum": "动量",
    "weight decay": "权重衰减",
    "regularization": "正则化",
    "l1 regularization": "L1正则化",
    "l2 regularization": "L2正则化",
    "dropout": "丢弃法",
    "batch normalization": "批归一化",
    "layer normalization": "层归一化",
    "activation function": "激活函数",
    "relu": "ReLU",
    "sigmoid": "Sigmoid",
    "tanh": "Tanh",
    "softmax": "Softmax",
    "leaky relu": "Leaky ReLU",
    "prelu": "PReLU",
    "elu": "ELU",
    "gelu": "GELU",
    "convolutional neural network": "卷积神经网络",
    "cnn": "卷积神经网络",
    "recurrent neural network": "循环神经网络",
    "rnn": "循环神经网络",
    "long short-term memory": "长短期记忆网络",
    "lstm": "长短期记忆网络",
    "gated recurrent unit": "门控循环单元",
    "gru": "门控循环单元",
    "transformer": "Transformer",
    "attention mechanism": "注意力机制",
    "self-attention": "自注意力",
    "multi-head attention": "多头注意力",
    "positional encoding": "位置编码",
    "feed-forward network": "前馈网络",
    "bert": "BERT",
    "bidirectional encoder representations from transformers": "基于Transformer的双向编码器表示",
    "gpt": "GPT",
    "generative pre-trained transformer": "生成式预训练Transformer",
    "large language model": "大语言模型",
    "llm": "大语言模型",
    "foundation model": "基础模型",
    "prompt": "提示",
    "prompt engineering": "提示工程",
    "fine-tuning": "微调",
    "pre-training": "预训练",
    "in-context learning": "上下文学习",
    "icl": "上下文学习",
    "chain-of-thought": "思维链",
    "cot": "思维链",
    "generative ai": "生成式AI",
    "computer vision": "计算机视觉",
    "cv": "计算机视觉",
    "natural language processing": "自然语言处理",
    "nlp": "自然语言处理",
    "speech recognition": "语音识别",
    "object detection": "目标检测",
    "image segmentation": "图像分割",
    "classification": "分类",
    "regression": "回归",
    "clustering": "聚类",
    "k-means": "K均值",
    "overfitting": "过拟合",
    "underfitting": "欠拟合",
    "bias": "偏差",
    "variance": "方差",
    "bias-variance tradeoff": "偏差-方差权衡",
    "precision": "精确率",
    "recall": "召回率",
    "f1 score": "F1分数",
    "accuracy": "准确率",
    "confusion matrix": "混淆矩阵",
    "roc curve": "ROC曲线",
    "auc": "AUC",
    "area under curve": "曲线下面积",
    "perceptron": "感知机",
    "multi-layer perceptron": "多层感知机",
    "mlp": "多层感知机",
    "autoencoder": "自编码器",
    "variational autoencoder": "变分自编码器",
    "vae": "变分自编码器",
    "generative adversarial network": "生成对抗网络",
    "gan": "生成对抗网络",
    "diffusion model": "扩散模型",
    "stable diffusion": "Stable Diffusion",
    "dall-e": "DALL-E",
    "midjourney": "Midjourney",
    "clip": "CLIP",
    "contrastive language-image pre-training": "对比语言-图像预训练",
    "flan": "FLAN",
    "instruction tuning": "指令微调",
    "alignment": "对齐",
    "rlhf": "基于人类反馈的强化学习",
    "reinforcement learning from human feedback": "基于人类反馈的强化学习",
    "reward model": "奖励模型",
    "policy gradient": "策略梯度",
    "ppo": "近端策略优化",
    "proximal policy optimization": "近端策略优化",
    "value function": "价值函数",
    "q-learning": "Q学习",
    "deep q-network": "深度Q网络",
    "dqn": "深度Q网络",
    "actor-critic": "演员-评论家",
    "a2c": "优势演员-评论家",
    "advantage actor-critic": "优势演员-评论家",
    "model-based": "基于模型",
    "model-free": "无模型",
    "tabular": "表格型",
    "function approximation": "函数近似",
    "state": "状态",
    "action": "动作",
    "reward": "奖励",
    "environment": "环境",
    "agent": "智能体",
    "transition": "转移",
    "markov decision process": "马尔可夫决策过程",
    "mdp": "马尔可夫决策过程",
    "partially observable markov decision process": "部分可观测马尔可夫决策过程",
    "pomdp": "部分可观测马尔可夫决策过程",
    "exploration vs exploitation": "探索与利用",
    "epsilon-greedy": "ε-贪婪",
    "softmax": "Softmax",
    "upper confidence bound": "置信上限",
    "ucb": "置信上限",
    "thompson sampling": "汤普森采样",
    "temporal difference learning": "时序差分学习",
    "td learning": "时序差分学习",
    "n-step learning": "n步学习",
    "eligibility trace": "资格迹",
}


def extract_text_from_pdf(pdf_path: Path) -> str:
    """从 PDF 提取文本"""
    if not PDF_AVAILABLE:
        raise ImportError("pdfplumber not installed")
    
    text = ""
    with pdfplumber.open(pdf_path) as pdf:
        for page in pdf.pages:
            page_text = page.extract_text()
            if page_text:
                text += page_text + "\n\n"
    return text


def translate_text(text: str, source: str = "en", target: str = "zh-CN") -> str:
    """翻译文本（优先使用学术词汇表，再用API）"""
    # 第一步：先用词汇表替换
    result = text
    for eng, chn in ACADEMIC_VOCAB.items():
        # 使用单词边界避免部分匹配
        pattern = re.compile(r'\b' + re.escape(eng) + r'\b', re.IGNORECASE)
        result = pattern.sub(chn, result)
    
    # 第二步：如果有翻译服务，继续翻译剩余部分
    if TRANSLATOR_AVAILABLE:
        try:
            max_length = 2000
            if len(result) <= max_length:
                return MicrosoftTranslator(source=source, target=target).translate(result)
            
            # 分段处理
            sentences = re.split(r'([.!?。！？])', result)
            chunks = []
            current_chunk = ""
            
            for i in range(0, len(sentences), 2):
                sentence = sentences[i] + (sentences[i+1] if i+1 < len(sentences) else "")
                if len(current_chunk) + len(sentence) <= max_length:
                    current_chunk += sentence
                else:
                    if current_chunk:
                        chunks.append(current_chunk)
                    current_chunk = sentence
            
            if current_chunk:
                chunks.append(current_chunk)
            
            translated_chunks = []
            for chunk in chunks:
                translated_chunk = MicrosoftTranslator(source=source, target=target).translate(chunk)
                translated_chunks.append(translated_chunk)
                time.sleep(0.5)
            
            return "".join(translated_chunks)
        except Exception as e:
            return f"[翻译失败: {str(e)}] {result}"
    else:
        return f"[翻译服务未安装] {result}"


def parse_sections(text: str) -> List[Dict[str, str]]:
    """解析文本为章节"""
    sections = []
    # 常见章节标题模式
    section_patterns = [
        r'^(Abstract|Introduction|Related Work|Method|Methods|Methodology|Experiment|Experiments|Results|Discussion|Conclusion|References?|Bibliography)',
        r'^(\d+\.?\d*\.?\s*[A-Z])',
    ]
    
    lines = text.split('\n')
    current_section = {'title': 'Abstract', 'content': ''}
    
    for line in lines:
        line = line.strip()
        if not line:
            continue
        
        # 检查是否是新章节
        is_new_section = False
        for pattern in section_patterns:
            if re.match(pattern, line, re.IGNORECASE):
                is_new_section = True
                break
        
        if is_new_section:
            if current_section['content'].strip():
                sections.append(current_section)
            current_section = {'title': line, 'content': ''}
        else:
            current_section['content'] += line + '\n'
    
    if current_section['content'].strip():
        sections.append(current_section)
    
    return sections


def generate_markdown(
    pdf_path: Path,
    output_dir: Path,
    bilingual: bool = False,
    sections: Optional[List[str]] = None,
    extract_images: bool = False,
    generate_html: bool = False,
) -> Dict[str, Any]:
    """生成 Markdown 阅读文档"""
    ensure_dir(output_dir)
    
    # 提取文本
    text = extract_text_from_pdf(pdf_path)
    parsed_sections = parse_sections(text)
    
    # 过滤章节
    if sections:
        filtered = []
        for sec in parsed_sections:
            for target in sections:
                if target.lower() in sec['title'].lower():
                    filtered.append(sec)
                    break
        parsed_sections = filtered
    
    # 生成 Markdown
    md_content = f"# {pdf_path.stem}\n\n"
    
    for sec in parsed_sections:
        md_content += f"## {sec['title']}\n\n"
        md_content += f"{sec['content']}\n\n"
        
        if bilingual:
            translated = translate_text(sec['content'])
            md_content += f"### 译文\n\n{translated}\n\n"
    
    # 保存文件
    md_file = output_dir / "paper.md"
    with open(md_file, "w", encoding="utf-8") as f:
        f.write(md_content)
    
    result = {"markdown": md_file}
    
    # 生成 HTML
    if generate_html:
        html_file = generate_reader_html(output_dir, title=pdf_path.stem)
        result["html"] = html_file
    
    return result


@click.command(name="read")
@click.argument("pdf_path", type=click.Path(exists=True, path_type=Path))
@click.option("--arxiv", "arxiv_id", help="从 arXiv ID 下载")
@click.option("--output", "-o", type=Path, help="输出目录")
@click.option("--bilingual", "-b", is_flag=True, help="创建中英文对照版")
@click.option("--sections", help="只翻译指定章节（逗号分隔）")
@click.option("--extract-images", "-i", is_flag=True, help="提取图片")
@click.option("--html", is_flag=True, help="生成 HTML 预览")
def read_cmd(
    pdf_path: Path,
    arxiv_id: Optional[str] = None,
    output: Optional[Path] = None,
    bilingual: bool = False,
    sections: Optional[str] = None,
    extract_images: bool = False,
    html: bool = False,
):
    """阅读和翻译论文，生成 Markdown 和 HTML 预览"""
    # 处理章节列表
    section_list = None
    if sections:
        section_list = [s.strip() for s in sections.split(",")]
    
    # 处理输出目录
    if not output:
        output = Path("reading") / pdf_path.stem
    
    # 从 arXiv 下载
    if arxiv_id:
        click.echo(f"正在从 arXiv 下载 {arxiv_id}...")
        # 这里可以实现下载逻辑
        pass
    
    click.echo(f"正在处理 {pdf_path}...")
    result = generate_markdown(
        pdf_path,
        output,
        bilingual=bilingual,
        sections=section_list,
        extract_images=extract_images,
        generate_html=html,
    )
    
    click.echo(f"完成！输出目录: {output}")
    if "html" in result:
        click.echo(f"HTML 预览: {result['html']}")
