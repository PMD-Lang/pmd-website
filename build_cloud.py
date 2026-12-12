#!/usr/bin/env python3
"""Build the Pmd Cloud / AWS page in 12 languages and wire it into the site.

Why a separate script: build_en.py / run_build_en.py predate the Pmd Web page
(their NAV and page list do not include it, and the Install copy has moved on),
so regenerating from them would regress existing pages. Instead, each Cloud
page reuses the chrome (header/nav/footer/language switcher) of that
language's existing Web page, which keeps all 12 languages consistent.

Run: python3 build_cloud.py   (idempotent)
The reused Web-page chrome carries the light/dark theme script, header
theme toggle and logo swap, so rebuilt Cloud pages keep the theme.
It also: adds a Cloud nav link to every existing page, and updates
sitemap.xml, assets/search-<lang>.json, llms.txt and llms-full.txt.
"""
import html, json, os, re

ROOT = os.path.dirname(os.path.abspath(__file__))
LANGS = ["en", "vi", "zh", "ja", "ko", "ru", "de", "fr", "es", "pt", "it", "nl"]
LASTMOD = "2026-12-12"

CODE_LAMBDA = """pmd new --lambda my-function
cd my-function
# build the bootstrap executable (see the generated README)
zip function.zip bootstrap
aws lambda create-function \\
  --function-name pmd-hello \\
  --runtime provided.al2023 \\
  --architectures arm64 \\
  --role arn:aws:iam::&lt;account-id&gt;:role/&lt;lambda-role&gt; \\
  --handler bootstrap \\
  --zip-file fileb://function.zip"""
CODE_DOCKER = """docker build -t pmd-web .
docker run --rm -p 8080:8080 pmd-web
curl -i http://127.0.0.1:8080/health
curl -i http://127.0.0.1:8080/metrics
docker tag pmd-web:latest &lt;account-id&gt;.dkr.ecr.&lt;region&gt;.amazonaws.com/pmd-web:latest
docker push &lt;account-id&gt;.dkr.ecr.&lt;region&gt;.amazonaws.com/pmd-web:latest"""
CODE_TF = """cd deploy/aws/terraform
terraform init
terraform plan
terraform apply"""

# title, desc, badge, intro, notice, then (heading, paragraph) sections,
# limits heading + 3 bullets, closing paragraph.
T = {
"en": dict(
 title="Pmd Cloud — Deploy Pmd on AWS",
 desc="Deploy Pmd on AWS: Lambda custom runtime (pmd new --lambda), Docker on ECS Fargate or App Runner, EC2 Graviton with Nginx, Terraform templates, /health and /metrics.",
 badge="New in Pmd 1.0.3",
 intro="A Pmd program is a standalone native binary with no external runtime, so it fits AWS naturally: the same binary runs as a Lambda custom runtime, in a container on ECS Fargate or App Runner, or directly on an EC2 instance — including Graviton (ARM64).",
 notice="<b>Status:</b> the Lambda scaffold, container setup and <code>deploy/aws/</code> templates are new in this release line and have not yet been run end-to-end against a live AWS account by the project. Test them in a sandbox account first, and review IAM roles and security groups before real traffic.",
 s=[("1. Lambda custom runtime",
     "<code>pmd new --lambda</code> scaffolds a function that runs as a custom runtime (<code>provided.al2023</code>): the generated <code>bootstrap</code> executable polls the Lambda Runtime API and answers one event at a time. No language runtime goes into the function package. Put an API Gateway or a Lambda function URL in front for HTTP, and match <code>--architectures</code> (<code>arm64</code> for Graviton, or <code>x86_64</code>) to the binary you built."),
    ("2. Containers: ECS Fargate and App Runner",
     "The repository <code>Dockerfile</code> builds a small image with the Pmd web server on port 8080. Push it to Amazon ECR, then run it on ECS Fargate (Application Load Balancer in front, target-group health check <code>/health</code>, ARM64 task platform for Graviton) or on App Runner for the least operational work (use an <code>x86_64</code> image there). TLS terminates at the load balancer or App Runner — Pmd itself does not terminate TLS."),
    ("3. EC2 Graviton with Nginx",
     "On a Graviton instance (for example the <code>t4g</code> family) running Ubuntu, install Pmd for <code>aarch64</code>, scaffold a site with <code>pmd new --web</code>, run it under systemd on <code>127.0.0.1:8080</code>, and let Nginx terminate TLS and proxy to it. Block direct access to port 8080 in the security group."),
    ("4. Terraform",
     "Templates under <code>deploy/aws/terraform/</code> describe the infrastructure as code so a deployment can be reviewed and repeated. Read the plan before applying — <code>apply</code> creates billable resources — and <code>destroy</code> test stacks when you are done."),
    ("5. Graviton (ARM64), health and metrics",
     "Pmd's AOT compiler targets Linux AArch64 ELF64 as well as x86_64, so the same <code>.pds</code> source builds for Graviton instances, ARM64 Lambda and ARM64 Fargate tasks; build and test for the architecture you deploy to. Pmd Web answers <code>GET /health</code> with JSON for load-balancer health checks and <code>GET /metrics</code> with text metrics to scrape; send logs to CloudWatch Logs.")],
 lh="Honest limits",
 limits=["The Pmd Web server is single-threaded and blocking today: scale out with Lambda concurrency, Fargate tasks or instances.",
         "No TLS, keep-alive or path parameters in Pmd itself; API routes match exactly.",
         "Start small, set an AWS Budgets alert before deploying, and verify current AWS pricing — prices vary by region."],
 closing="Full step-by-step instructions, including cost and credit notes, are in the AWS guide in the repository documentation (<code>docs/i18n/&lt;lang&gt;/aws.md</code>). Questions? Mail <a href=\"mailto:thuong@pmdlang.com\">thuong@pmdlang.com</a>."),
"vi": dict(
 title="Pmd Cloud — Triển khai Pmd trên AWS",
 desc="Triển khai Pmd trên AWS: Lambda custom runtime (pmd new --lambda), Docker trên ECS Fargate hoặc App Runner, EC2 Graviton với Nginx, template Terraform, /health và /metrics.",
 badge="Tính năng mới của Pmd 1.0.3",
 intro="Chương trình Pmd là binary native độc lập, không cần runtime ngoài, nên rất hợp với AWS: cùng một binary chạy dạng Lambda custom runtime, trong container trên ECS Fargate hoặc App Runner, hoặc trực tiếp trên EC2 — kể cả Graviton (ARM64).",
 notice="<b>Trạng thái:</b> scaffold Lambda, cấu hình container và template <code>deploy/aws/</code> là tính năng mới trong dòng phát hành này và dự án chưa chạy kiểm chứng đầu-cuối trên tài khoản AWS thật. Hãy test trong tài khoản sandbox trước, và rà soát IAM role cùng security group trước khi đón lưu lượng thật.",
 s=[("1. Lambda custom runtime",
     "<code>pmd new --lambda</code> tạo sẵn function chạy dạng custom runtime (<code>provided.al2023</code>): file thực thi <code>bootstrap</code> được sinh ra poll Lambda Runtime API và xử lý từng event. Gói function không chứa language runtime nào. Đặt API Gateway hoặc Lambda function URL phía trước để nhận HTTP, và chọn <code>--architectures</code> (<code>arm64</code> cho Graviton, hoặc <code>x86_64</code>) khớp với binary đã build."),
    ("2. Container: ECS Fargate và App Runner",
     "<code>Dockerfile</code> trong repo build image nhỏ chứa web server Pmd ở cổng 8080. Đẩy image lên Amazon ECR, rồi chạy trên ECS Fargate (Application Load Balancer phía trước, health check target group tại <code>/health</code>, nền tảng task ARM64 cho Graviton) hoặc App Runner để ít vận hành nhất (dùng image <code>x86_64</code> ở đó). TLS kết thúc ở load balancer hoặc App Runner — bản thân Pmd không kết thúc TLS."),
    ("3. EC2 Graviton với Nginx",
     "Trên instance Graviton (ví dụ họ <code>t4g</code>) chạy Ubuntu, cài Pmd cho <code>aarch64</code>, tạo site bằng <code>pmd new --web</code>, chạy bằng systemd ở <code>127.0.0.1:8080</code>, và để Nginx kết thúc TLS rồi proxy vào. Chặn truy cập trực tiếp cổng 8080 trong security group."),
    ("4. Terraform",
     "Template trong <code>deploy/aws/terraform/</code> mô tả hạ tầng dạng code để việc triển khai xem xét và lặp lại được. Đọc plan trước khi apply — <code>apply</code> tạo tài nguyên tính phí — và <code>destroy</code> các stack thử nghiệm khi xong."),
    ("5. Graviton (ARM64), health và metrics",
     "Trình biên dịch AOT của Pmd hỗ trợ Linux AArch64 ELF64 bên cạnh x86_64, nên cùng mã nguồn <code>.pds</code> build được cho instance Graviton, Lambda ARM64 và task Fargate ARM64; hãy build và test đúng kiến trúc sẽ deploy. Pmd Web trả lời <code>GET /health</code> bằng JSON cho health check của load balancer và <code>GET /metrics</code> bằng metrics dạng text để scrape; gửi log về CloudWatch Logs.")],
 lh="Giới hạn trung thực",
 limits=["Web server Pmd hiện single-thread và blocking: hãy scale out bằng concurrency Lambda, task Fargate hoặc instance.",
         "Pmd chưa có TLS, keep-alive hay path param; route API khớp chính xác.",
         "Bắt đầu nhỏ, đặt cảnh báo AWS Budgets trước khi deploy, và kiểm tra giá AWS hiện tại — giá khác nhau theo region."],
 closing="Hướng dẫn từng bước đầy đủ, gồm lưu ý chi phí và credit, nằm trong tài liệu AWS của repo (<code>docs/i18n/&lt;lang&gt;/aws.md</code>). Có câu hỏi? Gửi email <a href=\"mailto:thuong@pmdlang.com\">thuong@pmdlang.com</a>."),
"zh": dict(
 title="Pmd Cloud — 在 AWS 上部署 Pmd",
 desc="在 AWS 上部署 Pmd：Lambda 自定义运行时（pmd new --lambda）、ECS Fargate 或 App Runner 上的 Docker、带 Nginx 的 EC2 Graviton、Terraform 模板、/health 与 /metrics。",
 badge="Pmd 1.0.3 新功能",
 intro="Pmd 程序是无需外部运行时的独立原生二进制文件，因此很适合 AWS：同一个二进制文件可作为 Lambda 自定义运行时、在 ECS Fargate 或 App Runner 的容器中，或直接在 EC2 实例上运行——包括 Graviton (ARM64)。",
 notice="<b>状态：</b>Lambda 脚手架、容器配置和 <code>deploy/aws/</code> 模板是本发布线的新功能，项目尚未在真实 AWS 账户上端到端运行验证。请先在沙盒账户中测试，并在真实流量前检查 IAM 角色和安全组。",
 s=[("1. Lambda 自定义运行时",
     "<code>pmd new --lambda</code> 生成以自定义运行时（<code>provided.al2023</code>）运行的函数：生成的 <code>bootstrap</code> 可执行文件轮询 Lambda Runtime API，逐个处理事件。函数包中不包含任何语言运行时。在前面放置 API Gateway 或 Lambda 函数 URL 处理 HTTP，并让 <code>--architectures</code>（Graviton 用 <code>arm64</code>，或 <code>x86_64</code>）与构建的二进制文件一致。"),
    ("2. 容器：ECS Fargate 与 App Runner",
     "仓库的 <code>Dockerfile</code> 构建一个在 8080 端口运行 Pmd Web 服务器的小镜像。将其推送到 Amazon ECR，然后在 ECS Fargate 上运行（前面放 Application Load Balancer、目标组健康检查 <code>/health</code>、Graviton 使用 ARM64 任务平台），或在 App Runner 上以最少运维运行（那里使用 <code>x86_64</code> 镜像）。TLS 在负载均衡器或 App Runner 处终止——Pmd 本身不终止 TLS。"),
    ("3. 带 Nginx 的 EC2 Graviton",
     "在运行 Ubuntu 的 Graviton 实例（例如 <code>t4g</code> 系列）上，为 <code>aarch64</code> 安装 Pmd，用 <code>pmd new --web</code> 生成站点，用 systemd 在 <code>127.0.0.1:8080</code> 运行，并让 Nginx 终止 TLS 并反向代理。在安全组中阻止直接访问 8080 端口。"),
    ("4. Terraform",
     "<code>deploy/aws/terraform/</code> 中的模板以代码形式描述基础设施，使部署可审查、可重复。应用前阅读计划——<code>apply</code> 会创建收费资源——测试栈用完后执行 <code>destroy</code>。"),
    ("5. Graviton (ARM64)、健康检查与指标",
     "Pmd 的 AOT 编译器同时支持 Linux AArch64 ELF64 和 x86_64，因此同一份 <code>.pds</code> 源码可为 Graviton 实例、ARM64 Lambda 和 ARM64 Fargate 任务构建；请为部署架构构建并测试。Pmd Web 以 JSON 回答 <code>GET /health</code> 供负载均衡器健康检查，以文本指标回答 <code>GET /metrics</code> 供抓取；将日志发送到 CloudWatch Logs。")],
 lh="如实说明的限制",
 limits=["Pmd Web 服务器目前是单线程阻塞式：请通过 Lambda 并发、Fargate 任务或实例横向扩展。",
         "Pmd 本身没有 TLS、keep-alive 或路径参数；API 路由精确匹配。",
         "从小规格开始，部署前设置 AWS Budgets 警报，并核实当前 AWS 价格——价格随区域而异。"],
 closing="完整分步说明（包括成本与积分说明）见仓库文档中的 AWS 指南（<code>docs/i18n/&lt;lang&gt;/aws.md</code>）。有问题请发邮件至 <a href=\"mailto:thuong@pmdlang.com\">thuong@pmdlang.com</a>。"),
"ja": dict(
 title="Pmd Cloud — AWS に Pmd をデプロイ",
 desc="Pmd を AWS にデプロイ：Lambda カスタムランタイム（pmd new --lambda）、ECS Fargate / App Runner 上の Docker、Nginx 付き EC2 Graviton、Terraform テンプレート、/health と /metrics。",
 badge="Pmd 1.0.3 の新機能",
 intro="Pmd プログラムは外部ランタイム不要の単体ネイティブバイナリなので、AWS に自然に適合します。同じバイナリが Lambda カスタムランタイム、ECS Fargate や App Runner のコンテナ、あるいは EC2 インスタンス（Graviton (ARM64) を含む）で直接動きます。",
 notice="<b>状態：</b>Lambda 生成物、コンテナ構成、<code>deploy/aws/</code> テンプレートはこのリリースラインの新機能で、プロジェクトはまだ実際の AWS アカウントでエンドツーエンド実行していません。まずサンドボックスアカウントでテストし、実トラフィックの前に IAM ロールとセキュリティグループを確認してください。",
 s=[("1. Lambda カスタムランタイム",
     "<code>pmd new --lambda</code> はカスタムランタイム（<code>provided.al2023</code>）で動く関数を生成します。生成された <code>bootstrap</code> が Lambda Runtime API をポーリングし、イベントを1つずつ処理します。関数パッケージに言語ランタイムは入りません。HTTP 用に API Gateway か Lambda 関数 URL を前に置き、<code>--architectures</code>（Graviton は <code>arm64</code>、または <code>x86_64</code>）をビルドしたバイナリに合わせてください。"),
    ("2. コンテナ：ECS Fargate と App Runner",
     "リポジトリの <code>Dockerfile</code> はポート 8080 の Pmd Web サーバーを含む小さなイメージをビルドします。Amazon ECR にプッシュし、ECS Fargate（前に Application Load Balancer、ターゲットグループのヘルスチェック <code>/health</code>、Graviton は ARM64 タスクプラットフォーム）か、運用が最も少ない App Runner（そちらは <code>x86_64</code> イメージ）で実行します。TLS はロードバランサーか App Runner で終端します。Pmd 自体は TLS を終端しません。"),
    ("3. Nginx 付き EC2 Graviton",
     "Ubuntu を実行する Graviton インスタンス（例：<code>t4g</code> ファミリー）で <code>aarch64</code> 用 Pmd をインストールし、<code>pmd new --web</code> でサイトを生成し、systemd で <code>127.0.0.1:8080</code> に実行して、Nginx が TLS を終端してプロキシします。セキュリティグループでポート 8080 への直接アクセスを遮断してください。"),
    ("4. Terraform",
     "<code>deploy/aws/terraform/</code> のテンプレートはインフラをコードとして記述し、デプロイをレビュー・再現可能にします。適用前にプランを読んでください。<code>apply</code> は課金対象リソースを作成します。テスト用スタックは終わったら <code>destroy</code> してください。"),
    ("5. Graviton (ARM64)、ヘルスとメトリクス",
     "Pmd の AOT コンパイラは Linux AArch64 ELF64 と x86_64 の両方を対象とするため、同じ <code>.pds</code> ソースが Graviton インスタンス、ARM64 Lambda、ARM64 Fargate タスク向けにビルドできます。デプロイ先のアーキテクチャ向けにビルドしてテストしてください。Pmd Web は <code>GET /health</code> にロードバランサーのヘルスチェック用 JSON を、<code>GET /metrics</code> にスクレイプ用テキストメトリクスを返します。ログは CloudWatch Logs に送ってください。")],
 lh="正直な制限",
 limits=["Pmd Web サーバーは現在シングルスレッドでブロッキングです。Lambda の同時実行、Fargate タスク、インスタンスを増やしてスケールアウトしてください。",
         "Pmd 自体に TLS、keep-alive、パスパラメータはありません。API ルートは完全一致です。",
         "小さく始め、デプロイ前に AWS Budgets アラートを設定し、現在の AWS 価格を確認してください。価格はリージョンで異なります。"],
 closing="コストとクレジットの注意点を含む完全な手順は、リポジトリドキュメントの AWS ガイド（<code>docs/i18n/&lt;lang&gt;/aws.md</code>）にあります。質問は <a href=\"mailto:thuong@pmdlang.com\">thuong@pmdlang.com</a> へ。"),
"ko": dict(
 title="Pmd Cloud — AWS에 Pmd 배포",
 desc="AWS에 Pmd 배포: Lambda 커스텀 런타임(pmd new --lambda), ECS Fargate 또는 App Runner의 Docker, Nginx와 EC2 Graviton, Terraform 템플릿, /health와 /metrics.",
 badge="Pmd 1.0.3 새 기능",
 intro="Pmd 프로그램은 외부 런타임이 필요 없는 독립 네이티브 바이너리이므로 AWS에 자연스럽게 맞습니다. 같은 바이너리가 Lambda 커스텀 런타임, ECS Fargate나 App Runner의 컨테이너, 또는 EC2 인스턴스(Graviton (ARM64) 포함)에서 직접 실행됩니다.",
 notice="<b>상태:</b> Lambda 스캐폴드, 컨테이너 구성, <code>deploy/aws/</code> 템플릿은 이 릴리스 라인의 새 기능이며, 프로젝트가 아직 실제 AWS 계정에서 엔드투엔드로 실행해 보지 않았습니다. 먼저 샌드박스 계정에서 테스트하고, 실제 트래픽 전에 IAM 역할과 보안 그룹을 검토하세요.",
 s=[("1. Lambda 커스텀 런타임",
     "<code>pmd new --lambda</code>는 커스텀 런타임(<code>provided.al2023</code>)으로 실행되는 함수를 생성합니다. 생성된 <code>bootstrap</code>가 Lambda Runtime API를 폴링하며 이벤트를 하나씩 처리합니다. 함수 패키지에 언어 런타임이 들어가지 않습니다. HTTP를 위해 API Gateway나 Lambda 함수 URL을 앞에 두고, <code>--architectures</code>(Graviton은 <code>arm64</code>, 또는 <code>x86_64</code>)를 빌드한 바이너리에 맞추세요."),
    ("2. 컨테이너: ECS Fargate와 App Runner",
     "저장소의 <code>Dockerfile</code>은 8080 포트 Pmd 웹 서버가 들어 있는 작은 이미지를 빌드합니다. Amazon ECR에 푸시한 뒤 ECS Fargate(앞에 Application Load Balancer, 대상 그룹 헬스 체크 <code>/health</code>, Graviton은 ARM64 태스크 플랫폼)나 운영이 가장 적은 App Runner(그곳에서는 <code>x86_64</code> 이미지)에서 실행하세요. TLS는 로드 밸런서나 App Runner에서 종료됩니다. Pmd 자체는 TLS를 종료하지 않습니다."),
    ("3. Nginx와 EC2 Graviton",
     "Ubuntu를 실행하는 Graviton 인스턴스(예: <code>t4g</code> 패밀리)에서 <code>aarch64</code>용 Pmd를 설치하고, <code>pmd new --web</code>로 사이트를 생성해 systemd로 <code>127.0.0.1:8080</code>에서 실행하며, Nginx가 TLS를 종료하고 프록시하게 하세요. 보안 그룹에서 8080 포트 직접 접근을 막으세요."),
    ("4. Terraform",
     "<code>deploy/aws/terraform/</code>의 템플릿은 인프라를 코드로 기술해 배포를 검토하고 반복할 수 있게 합니다. 적용 전에 계획을 읽으세요. <code>apply</code>는 과금 리소스를 만듭니다. 테스트 스택은 끝나면 <code>destroy</code>하세요."),
    ("5. Graviton (ARM64), 헬스와 메트릭",
     "Pmd의 AOT 컴파일러는 Linux AArch64 ELF64와 x86_64를 모두 대상으로 하므로, 같은 <code>.pds</code> 소스가 Graviton 인스턴스, ARM64 Lambda, ARM64 Fargate 태스크용으로 빌드됩니다. 배포할 아키텍처용으로 빌드하고 테스트하세요. Pmd Web은 <code>GET /health</code>에 로드 밸런서 헬스 체크용 JSON을, <code>GET /metrics</code>에 스크레이프용 텍스트 메트릭을 반환합니다. 로그는 CloudWatch Logs로 보내세요.")],
 lh="솔직한 제한 사항",
 limits=["Pmd 웹 서버는 현재 단일 스레드 블로킹 방식입니다. Lambda 동시성, Fargate 태스크, 인스턴스를 늘려 스케일 아웃하세요.",
         "Pmd 자체에는 TLS, keep-alive, 경로 파라미터가 없습니다. API 라우트는 정확히 일치합니다.",
         "작게 시작하고, 배포 전에 AWS Budgets 알림을 설정하며, 현재 AWS 가격을 확인하세요. 가격은 리전마다 다릅니다."],
 closing="비용과 크레딧 참고 사항을 포함한 전체 단계별 안내는 저장소 문서의 AWS 가이드(<code>docs/i18n/&lt;lang&gt;/aws.md</code>)에 있습니다. 질문은 <a href=\"mailto:thuong@pmdlang.com\">thuong@pmdlang.com</a>으로 보내세요."),
"ru": dict(
 title="Pmd Cloud — развёртывание Pmd на AWS",
 desc="Развёртывание Pmd на AWS: Lambda custom runtime (pmd new --lambda), Docker на ECS Fargate или App Runner, EC2 Graviton с Nginx, шаблоны Terraform, /health и /metrics.",
 badge="Новое в Pmd 1.0.3",
 intro="Программа Pmd — автономный нативный бинарник без внешнего рантайма, поэтому она естественно подходит для AWS: один и тот же бинарник работает как Lambda custom runtime, в контейнере на ECS Fargate или App Runner, либо напрямую на EC2 — включая Graviton (ARM64).",
 notice="<b>Статус:</b> скаффолд Lambda, контейнерная конфигурация и шаблоны <code>deploy/aws/</code> — новые в этой линейке релизов, и проект ещё не запускал их сквозным образом на живом аккаунте AWS. Сначала протестируйте в песочнице и проверьте IAM-роли и группы безопасности перед реальным трафиком.",
 s=[("1. Lambda custom runtime",
     "<code>pmd new --lambda</code> создаёт функцию, работающую как custom runtime (<code>provided.al2023</code>): сгенерированный <code>bootstrap</code> опрашивает Lambda Runtime API и обрабатывает события по одному. В пакет функции не входит языковой рантайм. Поставьте спереди API Gateway или Lambda function URL для HTTP и подберите <code>--architectures</code> (<code>arm64</code> для Graviton или <code>x86_64</code>) под собранный бинарник."),
    ("2. Контейнеры: ECS Fargate и App Runner",
     "<code>Dockerfile</code> в репозитории собирает небольшой образ с веб-сервером Pmd на порту 8080. Отправьте его в Amazon ECR и запустите на ECS Fargate (Application Load Balancer спереди, health check целевой группы <code>/health</code>, платформа задачи ARM64 для Graviton) или на App Runner с минимумом эксплуатации (там используйте образ <code>x86_64</code>). TLS завершается на балансировщике или App Runner — сам Pmd TLS не завершает."),
    ("3. EC2 Graviton с Nginx",
     "На инстансе Graviton (например, семейства <code>t4g</code>) с Ubuntu установите Pmd для <code>aarch64</code>, создайте сайт через <code>pmd new --web</code>, запустите под systemd на <code>127.0.0.1:8080</code>, а Nginx пусть завершает TLS и проксирует. Заблокируйте прямой доступ к порту 8080 в группе безопасности."),
    ("4. Terraform",
     "Шаблоны в <code>deploy/aws/terraform/</code> описывают инфраструктуру как код, чтобы развёртывание можно было проверить и повторить. Читайте план перед применением — <code>apply</code> создаёт платные ресурсы — и делайте <code>destroy</code> тестовым стекам по завершении."),
    ("5. Graviton (ARM64), health и метрики",
     "AOT-компилятор Pmd нацелен на Linux AArch64 ELF64, а также на x86_64, поэтому один и тот же исходник <code>.pds</code> собирается для инстансов Graviton, Lambda ARM64 и задач Fargate ARM64; собирайте и тестируйте под архитектуру развёртывания. Pmd Web отвечает на <code>GET /health</code> JSON-ом для health check балансировщика, а на <code>GET /metrics</code> — текстовыми метриками для скрейпинга; логи отправляйте в CloudWatch Logs.")],
 lh="Честные ограничения",
 limits=["Веб-сервер Pmd сегодня однопоточный и блокирующий: масштабируйтесь параллельностью Lambda, задачами Fargate или инстансами.",
         "В самом Pmd нет TLS, keep-alive и параметров пути; маршруты API совпадают точно.",
         "Начинайте с малого, настройте оповещение AWS Budgets до развёртывания и проверяйте актуальные цены AWS — они различаются по регионам."],
 closing="Полные пошаговые инструкции, включая замечания о стоимости и кредитах, — в руководстве по AWS в документации репозитория (<code>docs/i18n/&lt;lang&gt;/aws.md</code>). Вопросы: <a href=\"mailto:thuong@pmdlang.com\">thuong@pmdlang.com</a>."),
"de": dict(
 title="Pmd Cloud — Pmd auf AWS deployen",
 desc="Pmd auf AWS deployen: Lambda Custom Runtime (pmd new --lambda), Docker auf ECS Fargate oder App Runner, EC2 Graviton mit Nginx, Terraform-Templates, /health und /metrics.",
 badge="Neu in Pmd 1.0.3",
 intro="Ein Pmd-Programm ist eine eigenständige native Binärdatei ohne externe Runtime und passt daher natürlich zu AWS: Dieselbe Binärdatei läuft als Lambda Custom Runtime, in einem Container auf ECS Fargate oder App Runner oder direkt auf einer EC2-Instanz — einschließlich Graviton (ARM64).",
 notice="<b>Status:</b> Das Lambda-Scaffold, die Container-Konfiguration und die <code>deploy/aws/</code>-Templates sind neu in dieser Release-Linie und wurden vom Projekt noch nicht Ende-zu-Ende gegen ein echtes AWS-Konto ausgeführt. Testen Sie sie zuerst in einem Sandbox-Konto und prüfen Sie IAM-Rollen und Security Groups vor echtem Traffic.",
 s=[("1. Lambda Custom Runtime",
     "<code>pmd new --lambda</code> erzeugt eine Funktion, die als Custom Runtime (<code>provided.al2023</code>) läuft: Die generierte <code>bootstrap</code>-Datei pollt die Lambda Runtime API und verarbeitet jeweils ein Ereignis. Keine Sprach-Runtime landet im Funktionspaket. Stellen Sie für HTTP ein API Gateway oder eine Lambda Function URL davor und stimmen Sie <code>--architectures</code> (<code>arm64</code> für Graviton oder <code>x86_64</code>) auf die gebaute Binärdatei ab."),
    ("2. Container: ECS Fargate und App Runner",
     "Das <code>Dockerfile</code> im Repository baut ein kleines Image mit dem Pmd-Webserver auf Port 8080. Pushen Sie es nach Amazon ECR und führen Sie es auf ECS Fargate aus (Application Load Balancer davor, Health Check der Target Group <code>/health</code>, ARM64-Task-Plattform für Graviton) oder auf App Runner mit dem geringsten Betriebsaufwand (dort ein <code>x86_64</code>-Image). TLS endet am Load Balancer oder App Runner — Pmd selbst terminiert kein TLS."),
    ("3. EC2 Graviton mit Nginx",
     "Auf einer Graviton-Instanz (z. B. Familie <code>t4g</code>) mit Ubuntu installieren Sie Pmd für <code>aarch64</code>, erzeugen eine Site mit <code>pmd new --web</code>, betreiben sie unter systemd auf <code>127.0.0.1:8080</code> und lassen Nginx TLS terminieren und proxen. Blockieren Sie direkten Zugriff auf Port 8080 in der Security Group."),
    ("4. Terraform",
     "Templates unter <code>deploy/aws/terraform/</code> beschreiben die Infrastruktur als Code, damit ein Deployment geprüft und wiederholt werden kann. Lesen Sie den Plan vor dem Anwenden — <code>apply</code> erstellt kostenpflichtige Ressourcen — und führen Sie für Test-Stacks danach <code>destroy</code> aus."),
    ("5. Graviton (ARM64), Health und Metrics",
     "Der AOT-Compiler von Pmd zielt auf Linux AArch64 ELF64 ebenso wie auf x86_64, sodass derselbe <code>.pds</code>-Quellcode für Graviton-Instanzen, ARM64-Lambda und ARM64-Fargate-Tasks baut; bauen und testen Sie für die Zielarchitektur. Pmd Web beantwortet <code>GET /health</code> mit JSON für Load-Balancer-Health-Checks und <code>GET /metrics</code> mit Text-Metrics zum Scrapen; senden Sie Logs an CloudWatch Logs.")],
 lh="Ehrliche Grenzen",
 limits=["Der Pmd-Webserver ist heute single-threaded und blockierend: Skalieren Sie über Lambda-Concurrency, Fargate-Tasks oder Instanzen.",
         "Kein TLS, Keep-Alive oder Pfadparameter in Pmd selbst; API-Routen matchen exakt.",
         "Beginnen Sie klein, setzen Sie vor dem Deployment einen AWS-Budgets-Alarm und prüfen Sie die aktuellen AWS-Preise — sie variieren je nach Region."],
 closing="Die vollständige Schritt-für-Schritt-Anleitung einschließlich Kosten- und Credit-Hinweisen steht in der AWS-Anleitung der Repository-Dokumentation (<code>docs/i18n/&lt;lang&gt;/aws.md</code>). Fragen an <a href=\"mailto:thuong@pmdlang.com\">thuong@pmdlang.com</a>."),
"fr": dict(
 title="Pmd Cloud — Déployer Pmd sur AWS",
 desc="Déployer Pmd sur AWS : runtime personnalisé Lambda (pmd new --lambda), Docker sur ECS Fargate ou App Runner, EC2 Graviton avec Nginx, modèles Terraform, /health et /metrics.",
 badge="Nouveau dans Pmd 1.0.3",
 intro="Un programme Pmd est un binaire natif autonome sans runtime externe, donc adapté naturellement à AWS : le même binaire tourne comme runtime personnalisé Lambda, dans un conteneur sur ECS Fargate ou App Runner, ou directement sur une instance EC2 — y compris Graviton (ARM64).",
 notice="<b>Statut :</b> le squelette Lambda, la configuration conteneur et les modèles <code>deploy/aws/</code> sont nouveaux dans cette lignée de versions et n'ont pas encore été exécutés de bout en bout sur un compte AWS réel par le projet. Testez-les d'abord dans un compte sandbox et vérifiez les rôles IAM et groupes de sécurité avant le trafic réel.",
 s=[("1. Runtime personnalisé Lambda",
     "<code>pmd new --lambda</code> génère une fonction qui tourne comme runtime personnalisé (<code>provided.al2023</code>) : l'exécutable <code>bootstrap</code> généré interroge l'API Runtime de Lambda et traite un événement à la fois. Aucun runtime de langage n'entre dans le package. Placez devant une API Gateway ou une URL de fonction Lambda pour HTTP, et accordez <code>--architectures</code> (<code>arm64</code> pour Graviton, ou <code>x86_64</code>) au binaire compilé."),
    ("2. Conteneurs : ECS Fargate et App Runner",
     "Le <code>Dockerfile</code> du dépôt construit une petite image avec le serveur web Pmd sur le port 8080. Poussez-la vers Amazon ECR, puis exécutez-la sur ECS Fargate (Application Load Balancer devant, health check du groupe cible <code>/health</code>, plateforme de tâche ARM64 pour Graviton) ou sur App Runner pour le moins d'exploitation (image <code>x86_64</code> là-bas). TLS se termine à l'équilibreur ou à App Runner — Pmd lui-même ne termine pas TLS."),
    ("3. EC2 Graviton avec Nginx",
     "Sur une instance Graviton (par exemple famille <code>t4g</code>) sous Ubuntu, installez Pmd pour <code>aarch64</code>, générez un site avec <code>pmd new --web</code>, lancez-le sous systemd sur <code>127.0.0.1:8080</code>, et laissez Nginx terminer TLS et servir de proxy. Bloquez l'accès direct au port 8080 dans le groupe de sécurité."),
    ("4. Terraform",
     "Les modèles sous <code>deploy/aws/terraform/</code> décrivent l'infrastructure en code afin qu'un déploiement puisse être relu et répété. Lisez le plan avant d'appliquer — <code>apply</code> crée des ressources facturées — et faites <code>destroy</code> sur les piles de test une fois terminé."),
    ("5. Graviton (ARM64), santé et métriques",
     "Le compilateur AOT de Pmd cible Linux AArch64 ELF64 ainsi que x86_64, donc le même source <code>.pds</code> se compile pour les instances Graviton, Lambda ARM64 et les tâches Fargate ARM64 ; compilez et testez pour l'architecture de déploiement. Pmd Web répond à <code>GET /health</code> en JSON pour les health checks de l'équilibreur et à <code>GET /metrics</code> en métriques texte à scraper ; envoyez les journaux vers CloudWatch Logs.")],
 lh="Limites honnêtes",
 limits=["Le serveur web Pmd est aujourd'hui monothread et bloquant : montez en charge avec la concurrence Lambda, des tâches Fargate ou des instances.",
         "Pas de TLS, keep-alive ni paramètres de chemin dans Pmd lui-même ; les routes API correspondent exactement.",
         "Commencez petit, posez une alerte AWS Budgets avant de déployer et vérifiez les prix AWS actuels — ils varient selon la région."],
 closing="Les instructions complètes pas à pas, y compris les notes de coûts et crédits, sont dans le guide AWS de la documentation du dépôt (<code>docs/i18n/&lt;lang&gt;/aws.md</code>). Questions : <a href=\"mailto:thuong@pmdlang.com\">thuong@pmdlang.com</a>."),
"es": dict(
 title="Pmd Cloud — Desplegar Pmd en AWS",
 desc="Desplegar Pmd en AWS: runtime personalizado de Lambda (pmd new --lambda), Docker en ECS Fargate o App Runner, EC2 Graviton con Nginx, plantillas Terraform, /health y /metrics.",
 badge="Nuevo en Pmd 1.0.3",
 intro="Un programa Pmd es un binario nativo independiente sin runtime externo, así que encaja naturalmente en AWS: el mismo binario se ejecuta como runtime personalizado de Lambda, en un contenedor en ECS Fargate o App Runner, o directamente en una instancia EC2, incluido Graviton (ARM64).",
 notice="<b>Estado:</b> el esqueleto Lambda, la configuración de contenedor y las plantillas <code>deploy/aws/</code> son nuevos en esta línea de versiones y el proyecto aún no los ha ejecutado de extremo a extremo en una cuenta AWS real. Pruébalos primero en una cuenta sandbox y revisa roles IAM y grupos de seguridad antes del tráfico real.",
 s=[("1. Runtime personalizado de Lambda",
     "<code>pmd new --lambda</code> genera una función que se ejecuta como runtime personalizado (<code>provided.al2023</code>): el ejecutable <code>bootstrap</code> generado consulta la API Runtime de Lambda y procesa un evento cada vez. Ningún runtime de lenguaje entra en el paquete. Pon delante una API Gateway o una URL de función Lambda para HTTP y ajusta <code>--architectures</code> (<code>arm64</code> para Graviton, o <code>x86_64</code>) al binario compilado."),
    ("2. Contenedores: ECS Fargate y App Runner",
     "El <code>Dockerfile</code> del repositorio construye una imagen pequeña con el servidor web Pmd en el puerto 8080. Súbela a Amazon ECR y ejecútala en ECS Fargate (Application Load Balancer delante, health check del grupo destino <code>/health</code>, plataforma de tarea ARM64 para Graviton) o en App Runner con la menor operación (imagen <code>x86_64</code> allí). TLS termina en el balanceador o App Runner: Pmd en sí no termina TLS."),
    ("3. EC2 Graviton con Nginx",
     "En una instancia Graviton (por ejemplo familia <code>t4g</code>) con Ubuntu, instala Pmd para <code>aarch64</code>, genera un sitio con <code>pmd new --web</code>, ejecútalo con systemd en <code>127.0.0.1:8080</code> y deja que Nginx termine TLS y haga de proxy. Bloquea el acceso directo al puerto 8080 en el grupo de seguridad."),
    ("4. Terraform",
     "Las plantillas en <code>deploy/aws/terraform/</code> describen la infraestructura como código para que un despliegue pueda revisarse y repetirse. Lee el plan antes de aplicar: <code>apply</code> crea recursos facturables. Haz <code>destroy</code> en pilas de prueba al terminar."),
    ("5. Graviton (ARM64), salud y métricas",
     "El compilador AOT de Pmd apunta a Linux AArch64 ELF64 además de x86_64, así que el mismo fuente <code>.pds</code> se compila para instancias Graviton, Lambda ARM64 y tareas Fargate ARM64; compila y prueba para la arquitectura de despliegue. Pmd Web responde a <code>GET /health</code> con JSON para health checks del balanceador y a <code>GET /metrics</code> con métricas de texto para scrape; envía registros a CloudWatch Logs.")],
 lh="Límites honestos",
 limits=["El servidor web Pmd hoy es de un solo hilo y bloqueante: escala con concurrencia de Lambda, tareas Fargate o instancias.",
         "Sin TLS, keep-alive ni parámetros de ruta en el propio Pmd; las rutas API coinciden exactamente.",
         "Empieza pequeño, pon una alerta de AWS Budgets antes de desplegar y verifica los precios actuales de AWS: varían por región."],
 closing="Las instrucciones completas paso a paso, incluidas notas de coste y créditos, están en la guía AWS de la documentación del repositorio (<code>docs/i18n/&lt;lang&gt;/aws.md</code>). Preguntas: <a href=\"mailto:thuong@pmdlang.com\">thuong@pmdlang.com</a>."),
"pt": dict(
 title="Pmd Cloud — Implantar o Pmd na AWS",
 desc="Implantar o Pmd na AWS: runtime personalizado do Lambda (pmd new --lambda), Docker no ECS Fargate ou App Runner, EC2 Graviton com Nginx, modelos Terraform, /health e /metrics.",
 badge="Novo no Pmd 1.0.3",
 intro="Um programa Pmd é um binário nativo independente, sem runtime externo, por isso encaixa naturalmente na AWS: o mesmo binário corre como runtime personalizado do Lambda, num contentor no ECS Fargate ou App Runner, ou diretamente numa instância EC2 — incluindo Graviton (ARM64).",
 notice="<b>Estado:</b> o esqueleto Lambda, a configuração de contentor e os modelos <code>deploy/aws/</code> são novos nesta linha de versões e o projeto ainda não os executou de ponta a ponta numa conta AWS real. Teste-os primeiro numa conta sandbox e reveja funções IAM e grupos de segurança antes de tráfego real.",
 s=[("1. Runtime personalizado do Lambda",
     "<code>pmd new --lambda</code> gera uma função que corre como runtime personalizado (<code>provided.al2023</code>): o executável <code>bootstrap</code> gerado consulta a API Runtime do Lambda e processa um evento de cada vez. Nenhum runtime de linguagem entra no pacote. Coloque à frente uma API Gateway ou um URL de função Lambda para HTTP e ajuste <code>--architectures</code> (<code>arm64</code> para Graviton, ou <code>x86_64</code>) ao binário compilado."),
    ("2. Contentores: ECS Fargate e App Runner",
     "O <code>Dockerfile</code> do repositório constrói uma imagem pequena com o servidor web Pmd na porta 8080. Envie-a para o Amazon ECR e corra-a no ECS Fargate (Application Load Balancer à frente, health check do grupo de destino <code>/health</code>, plataforma de tarefa ARM64 para Graviton) ou no App Runner com a menor operação (imagem <code>x86_64</code> lá). O TLS termina no balanceador ou no App Runner — o Pmd em si não termina TLS."),
    ("3. EC2 Graviton com Nginx",
     "Numa instância Graviton (por exemplo família <code>t4g</code>) com Ubuntu, instale o Pmd para <code>aarch64</code>, gere um site com <code>pmd new --web</code>, corra-o com systemd em <code>127.0.0.1:8080</code> e deixe o Nginx terminar o TLS e fazer proxy. Bloqueie o acesso direto à porta 8080 no grupo de segurança."),
    ("4. Terraform",
     "Os modelos em <code>deploy/aws/terraform/</code> descrevem a infraestrutura como código para que uma implantação possa ser revista e repetida. Leia o plano antes de aplicar — <code>apply</code> cria recursos faturáveis — e faça <code>destroy</code> em pilhas de teste quando terminar."),
    ("5. Graviton (ARM64), saúde e métricas",
     "O compilador AOT do Pmd visa Linux AArch64 ELF64 além de x86_64, por isso o mesmo código <code>.pds</code> compila para instâncias Graviton, Lambda ARM64 e tarefas Fargate ARM64; compile e teste para a arquitetura de implantação. O Pmd Web responde a <code>GET /health</code> com JSON para health checks do balanceador e a <code>GET /metrics</code> com métricas de texto para scrape; envie registos para o CloudWatch Logs.")],
 lh="Limites honestos",
 limits=["O servidor web Pmd é hoje de thread única e bloqueante: escale com concorrência Lambda, tarefas Fargate ou instâncias.",
         "Sem TLS, keep-alive ou parâmetros de caminho no próprio Pmd; rotas API correspondem exatamente.",
         "Comece pequeno, defina um alerta AWS Budgets antes de implantar e verifique os preços atuais da AWS — variam por região."],
 closing="As instruções completas passo a passo, incluindo notas de custo e créditos, estão no guia AWS da documentação do repositório (<code>docs/i18n/&lt;lang&gt;/aws.md</code>). Perguntas: <a href=\"mailto:thuong@pmdlang.com\">thuong@pmdlang.com</a>."),
"it": dict(
 title="Pmd Cloud — Distribuire Pmd su AWS",
 desc="Distribuire Pmd su AWS: runtime personalizzato Lambda (pmd new --lambda), Docker su ECS Fargate o App Runner, EC2 Graviton con Nginx, modelli Terraform, /health e /metrics.",
 badge="Novità in Pmd 1.0.3",
 intro="Un programma Pmd è un binario nativo autonomo senza runtime esterno, quindi si adatta naturalmente ad AWS: lo stesso binario gira come runtime personalizzato Lambda, in un container su ECS Fargate o App Runner, o direttamente su un'istanza EC2 — incluso Graviton (ARM64).",
 notice="<b>Stato:</b> lo scheletro Lambda, la configurazione container e i modelli <code>deploy/aws/</code> sono nuovi in questa linea di release e il progetto non li ha ancora eseguiti end-to-end su un account AWS reale. Provali prima in un account sandbox e controlla ruoli IAM e gruppi di sicurezza prima del traffico reale.",
 s=[("1. Runtime personalizzato Lambda",
     "<code>pmd new --lambda</code> genera una funzione che gira come runtime personalizzato (<code>provided.al2023</code>): l'eseguibile <code>bootstrap</code> generato interroga l'API Runtime di Lambda ed elabora un evento alla volta. Nessun runtime di linguaggio entra nel pacchetto. Metti davanti un'API Gateway o un URL di funzione Lambda per HTTP e adatta <code>--architectures</code> (<code>arm64</code> per Graviton, o <code>x86_64</code>) al binario compilato."),
    ("2. Container: ECS Fargate e App Runner",
     "Il <code>Dockerfile</code> del repository costruisce una piccola immagine con il server web Pmd sulla porta 8080. Caricala su Amazon ECR ed eseguila su ECS Fargate (Application Load Balancer davanti, health check del gruppo target <code>/health</code>, piattaforma task ARM64 per Graviton) o su App Runner con la minima gestione (immagine <code>x86_64</code> lì). TLS termina al bilanciatore o ad App Runner: Pmd in sé non termina TLS."),
    ("3. EC2 Graviton con Nginx",
     "Su un'istanza Graviton (ad esempio famiglia <code>t4g</code>) con Ubuntu, installa Pmd per <code>aarch64</code>, genera un sito con <code>pmd new --web</code>, eseguilo con systemd su <code>127.0.0.1:8080</code> e lascia che Nginx termini TLS e faccia da proxy. Blocca l'accesso diretto alla porta 8080 nel gruppo di sicurezza."),
    ("4. Terraform",
     "I modelli in <code>deploy/aws/terraform/</code> descrivono l'infrastruttura come codice, così un deployment può essere rivisto e ripetuto. Leggi il piano prima di applicare: <code>apply</code> crea risorse a pagamento. Fai <code>destroy</code> degli stack di test quando hai finito."),
    ("5. Graviton (ARM64), health e metriche",
     "Il compilatore AOT di Pmd punta a Linux AArch64 ELF64 oltre che a x86_64, quindi lo stesso sorgente <code>.pds</code> si compila per istanze Graviton, Lambda ARM64 e task Fargate ARM64; compila e prova per l'architettura di deployment. Pmd Web risponde a <code>GET /health</code> con JSON per gli health check del bilanciatore e a <code>GET /metrics</code> con metriche testuali da scrape; invia i log a CloudWatch Logs.")],
 lh="Limiti onesti",
 limits=["Il server web Pmd oggi è a thread singolo e bloccante: scala con concorrenza Lambda, task Fargate o istanze.",
         "Nessun TLS, keep-alive o parametro di percorso in Pmd stesso; le rotte API corrispondono esattamente.",
         "Inizia in piccolo, imposta un avviso AWS Budgets prima del deployment e verifica i prezzi AWS attuali: variano per regione."],
 closing="Le istruzioni complete passo passo, incluse note su costi e crediti, sono nella guida AWS della documentazione del repository (<code>docs/i18n/&lt;lang&gt;/aws.md</code>). Domande: <a href=\"mailto:thuong@pmdlang.com\">thuong@pmdlang.com</a>."),
"nl": dict(
 title="Pmd Cloud — Pmd deployen op AWS",
 desc="Pmd deployen op AWS: Lambda custom runtime (pmd new --lambda), Docker op ECS Fargate of App Runner, EC2 Graviton met Nginx, Terraform-templates, /health en /metrics.",
 badge="Nieuw in Pmd 1.0.3",
 intro="Een Pmd-programma is een zelfstandige native binary zonder externe runtime en past daardoor natuurlijk bij AWS: dezelfde binary draait als Lambda custom runtime, in een container op ECS Fargate of App Runner, of direct op een EC2-instantie — inclusief Graviton (ARM64).",
 notice="<b>Status:</b> het Lambda-skelet, de containerconfiguratie en de <code>deploy/aws/</code>-templates zijn nieuw in deze releaselijn en zijn door het project nog niet end-to-end tegen een echt AWS-account gedraaid. Test ze eerst in een sandboxaccount en controleer IAM-rollen en security groups vóór echt verkeer.",
 s=[("1. Lambda custom runtime",
     "<code>pmd new --lambda</code> genereert een functie die draait als custom runtime (<code>provided.al2023</code>): het gegenereerde <code>bootstrap</code>-bestand pollt de Lambda Runtime API en verwerkt één event tegelijk. Er gaat geen taalruntime in het functiepakket. Zet er voor HTTP een API Gateway of Lambda-functie-URL voor en stem <code>--architectures</code> (<code>arm64</code> voor Graviton, of <code>x86_64</code>) af op de gebouwde binary."),
    ("2. Containers: ECS Fargate en App Runner",
     "De <code>Dockerfile</code> in de repository bouwt een kleine image met de Pmd-webserver op poort 8080. Push die naar Amazon ECR en draai haar op ECS Fargate (Application Load Balancer ervoor, health check van de target group <code>/health</code>, ARM64-taakplatform voor Graviton) of op App Runner met het minste beheer (daar een <code>x86_64</code>-image). TLS eindigt bij de load balancer of App Runner — Pmd zelf termineert geen TLS."),
    ("3. EC2 Graviton met Nginx",
     "Installeer op een Graviton-instantie (bijvoorbeeld familie <code>t4g</code>) met Ubuntu Pmd voor <code>aarch64</code>, genereer een site met <code>pmd new --web</code>, draai die onder systemd op <code>127.0.0.1:8080</code> en laat Nginx TLS termineren en proxyen. Blokkeer directe toegang tot poort 8080 in de security group."),
    ("4. Terraform",
     "Templates onder <code>deploy/aws/terraform/</code> beschrijven infrastructuur als code, zodat een deployment kan worden beoordeeld en herhaald. Lees het plan vóór het toepassen — <code>apply</code> maakt factureerbare resources aan — en voer <code>destroy</code> uit voor teststacks als je klaar bent."),
    ("5. Graviton (ARM64), health en metrics",
     "De AOT-compiler van Pmd richt zich op Linux AArch64 ELF64 én x86_64, dus dezelfde <code>.pds</code>-bron bouwt voor Graviton-instanties, ARM64 Lambda en ARM64 Fargate-taken; bouw en test voor de doelarchitectuur. Pmd Web beantwoordt <code>GET /health</code> met JSON voor load-balancer-health-checks en <code>GET /metrics</code> met tekstmetrics om te scrapen; stuur logs naar CloudWatch Logs.")],
 lh="Eerlijke grenzen",
 limits=["De Pmd-webserver is vandaag single-threaded en blokkerend: schaal uit met Lambda-concurrency, Fargate-taken of instanties.",
         "Geen TLS, keep-alive of padparameters in Pmd zelf; API-routes matchen exact.",
         "Begin klein, zet vóór deployment een AWS Budgets-alarm en controleer actuele AWS-prijzen — die verschillen per regio."],
 closing="De volledige stap-voor-stapinstructies, inclusief kosten- en creditnotities, staan in de AWS-gids in de repositorydocumentatie (<code>docs/i18n/&lt;lang&gt;/aws.md</code>). Vragen: <a href=\"mailto:thuong@pmdlang.com\">thuong@pmdlang.com</a>."),
}


# Section 6 (cloud programs) per language. Wording is deliberately honest:
# applications are being prepared; Pmd is not an AWS/NVIDIA member or partner,
# and GPU support is a future roadmap item, not a current capability.
PARTNER = {
"en": ("6. Cloud programs: AWS Activate and NVIDIA Inception",
 "We are preparing applications to AWS Activate and NVIDIA Inception — to validate the deployment paths above on real cloud accounts, benchmark AI code-generation tooling, and explore a future GPU schedule-hint design. This is a plan, not a membership: Pmd is not currently a member or partner of AWS or NVIDIA, and neither company endorses Pmd. GPU support is likewise a future roadmap item — Pmd does not support GPU or CUDA today."),
"vi": ("6. Chương trình cloud: AWS Activate và NVIDIA Inception",
 "Chúng tôi đang chuẩn bị hồ sơ AWS Activate và NVIDIA Inception — để kiểm chứng các đường triển khai ở trên trên tài khoản cloud thật, benchmark công cụ sinh code bằng AI, và nghiên cứu thiết kế GPU schedule hint trong tương lai. Đây là kế hoạch, không phải tư cách thành viên: Pmd hiện không phải thành viên hay đối tác của AWS hoặc NVIDIA, và không công ty nào trong hai công ty bảo chứng cho Pmd. Hỗ trợ GPU cũng là lộ trình tương lai — Pmd hiện không hỗ trợ GPU hay CUDA."),
"zh": ("6. 云计划：AWS Activate 与 NVIDIA Inception",
 "我们正在准备 AWS Activate 和 NVIDIA Inception 的申请——以便在真实云账户上验证上述部署路径、基准测试 AI 代码生成工具，并探索未来的 GPU 调度提示设计。这是计划，不是成员资格：Pmd 目前不是 AWS 或 NVIDIA 的成员或合作伙伴，两家公司也未为 Pmd 背书。GPU 支持同样是未来路线图事项——Pmd 目前不支持 GPU 或 CUDA。"),
"ja": ("6. クラウドプログラム：AWS Activate と NVIDIA Inception",
 "私たちは AWS Activate と NVIDIA Inception への申請を準備しています。目的は、上記のデプロイ経路を実際のクラウドアカウントで検証し、AI コード生成ツールをベンチマークし、将来の GPU スケジュールヒント設計を検討することです。これは計画であり、メンバーシップではありません。Pmd は現在 AWS や NVIDIA のメンバーやパートナーではなく、どちらの企業も Pmd を推薦していません。GPU サポートも将来のロードマップ項目です。Pmd は現在 GPU や CUDA をサポートしていません。"),
"ko": ("6. 클라우드 프로그램: AWS Activate와 NVIDIA Inception",
 "우리는 AWS Activate와 NVIDIA Inception 신청을 준비하고 있습니다. 위 배포 경로를 실제 클라우드 계정에서 검증하고, AI 코드 생성 도구를 벤치마크하며, 미래의 GPU 스케줄 힌트 설계를 탐색하기 위해서입니다. 이는 계획이지 멤버십이 아닙니다. Pmd는 현재 AWS나 NVIDIA의 멤버나 파트너가 아니며, 두 회사 모두 Pmd를 보증하지 않습니다. GPU 지원 역시 미래 로드맵 항목입니다. Pmd는 현재 GPU나 CUDA를 지원하지 않습니다."),
"ru": ("6. Облачные программы: AWS Activate и NVIDIA Inception",
 "Мы готовим заявки в AWS Activate и NVIDIA Inception — чтобы проверить описанные выше пути развёртывания на реальных облачных аккаунтах, протестировать инструменты генерации кода ИИ и изучить будущий дизайн GPU schedule hint. Это план, а не членство: Pmd сейчас не является участником или партнёром AWS или NVIDIA, и ни одна из компаний не одобряет Pmd. Поддержка GPU — также пункт будущей дорожной карты: сегодня Pmd не поддерживает GPU или CUDA."),
"de": ("6. Cloud-Programme: AWS Activate und NVIDIA Inception",
 "Wir bereiten Anträge für AWS Activate und NVIDIA Inception vor — um die oben genannten Deployment-Wege auf echten Cloud-Konten zu validieren, KI-Codegenerierungswerkzeuge zu benchmarken und ein künftiges GPU-Schedule-Hint-Design zu erkunden. Das ist ein Plan, keine Mitgliedschaft: Pmd ist derzeit kein Mitglied oder Partner von AWS oder NVIDIA, und keines der beiden Unternehmen empfiehlt Pmd. GPU-Support ist ebenfalls ein künftiger Roadmap-Punkt — Pmd unterstützt heute weder GPU noch CUDA."),
"fr": ("6. Programmes cloud : AWS Activate et NVIDIA Inception",
 "Nous préparons des candidatures à AWS Activate et NVIDIA Inception — pour valider les voies de déploiement ci-dessus sur de vrais comptes cloud, mesurer les outils de génération de code par IA et explorer une future conception d'indices d'ordonnancement GPU. C'est un plan, pas une adhésion : Pmd n'est actuellement ni membre ni partenaire d'AWS ou de NVIDIA, et aucune des deux entreprises ne cautionne Pmd. Le support GPU est lui aussi un élément de feuille de route future — Pmd ne supporte ni GPU ni CUDA aujourd'hui."),
"es": ("6. Programas cloud: AWS Activate y NVIDIA Inception",
 "Estamos preparando solicitudes para AWS Activate y NVIDIA Inception: para validar las vías de despliegue anteriores en cuentas cloud reales, medir herramientas de generación de código con IA y explorar un futuro diseño de schedule hints para GPU. Es un plan, no una membresía: Pmd no es actualmente miembro ni socio de AWS o NVIDIA, y ninguna de las dos empresas avala a Pmd. El soporte GPU es igualmente un elemento futuro de la hoja de ruta: Pmd hoy no soporta GPU ni CUDA."),
"pt": ("6. Programas cloud: AWS Activate e NVIDIA Inception",
 "Estamos a preparar candidaturas ao AWS Activate e ao NVIDIA Inception — para validar as vias de implantação acima em contas cloud reais, medir ferramentas de geração de código com IA e explorar um futuro desenho de schedule hints para GPU. Isto é um plano, não uma adesão: o Pmd não é atualmente membro nem parceiro da AWS ou da NVIDIA, e nenhuma das empresas endossa o Pmd. O suporte a GPU é igualmente um item futuro do roteiro — o Pmd hoje não suporta GPU nem CUDA."),
"it": ("6. Programmi cloud: AWS Activate e NVIDIA Inception",
 "Stiamo preparando le candidature ad AWS Activate e NVIDIA Inception: per convalidare le vie di deployment sopra su account cloud reali, misurare gli strumenti di generazione di codice con IA ed esplorare un futuro design di schedule hint per GPU. È un piano, non un'adesione: Pmd non è attualmente membro o partner di AWS o NVIDIA, e nessuna delle due aziende avalla Pmd. Anche il supporto GPU è un elemento futuro della roadmap: oggi Pmd non supporta GPU né CUDA."),
"nl": ("6. Cloudprogramma's: AWS Activate en NVIDIA Inception",
 "We bereiden aanvragen voor AWS Activate en NVIDIA Inception voor — om de bovenstaande deploymentroutes op echte cloudaccounts te valideren, AI-codegeneratietools te benchmarken en een toekomstig GPU-schedule-hintontwerp te verkennen. Dit is een plan, geen lidmaatschap: Pmd is momenteel geen lid of partner van AWS of NVIDIA, en geen van beide bedrijven onderschrijft Pmd. GPU-ondersteuning is eveneens een toekomstig roadmapitem — Pmd ondersteunt vandaag geen GPU of CUDA."),
}

def prefix(lang):
    return "" if lang == "en" else "/" + lang

def body(lang):
    t = T[lang]
    codes = [CODE_LAMBDA, CODE_DOCKER, None, CODE_TF, None]
    out = ["<h1>Pmd Cloud</h1>",
           f'<p><span class="badge green">{html.escape(t["badge"])}</span></p>',
           f"<p>{t['intro']}</p>",
           f'<div class="notice">{t["notice"]}</div>']
    for (h, p), code in zip(t["s"], codes):
        out.append(f"<h2>{html.escape(h)}</h2>")
        out.append(f"<p>{p}</p>")
        if code:
            out.append(f"<pre><code>{code}</code></pre>")
    ph, pp = PARTNER[lang]
    out.append(f"<h2>{html.escape(ph)}</h2>")
    out.append(f"<p>{pp}</p>")
    out.append(f"<h2>{html.escape(t['lh'])}</h2>")
    out.append("<ul>" + "".join(f"<li>{x}</li>" for x in t["limits"]) + "</ul>")
    out.append(f"<p>{t['closing']}</p>")
    return "\n".join(out)

def cloud_page(lang):
    """Reuse the chrome of this language's Web page."""
    src = os.path.join(ROOT, "" if lang == "en" else lang, "web", "index.html")
    page = open(src).read()
    t = T[lang]
    p = prefix(lang)
    # head: title/description/canonical/hreflang/og follow the site convention
    # (canonical points at the English URL, as on every other page).
    page = re.sub(r"<title>.*?</title>",
                  f"<title>{html.escape(t['title'])} — Pmd (.pd)</title>", page, count=1)
    page = re.sub(r'<meta name="description" content="[^"]*">',
                  f'<meta name="description" content="{html.escape(t["desc"], quote=True)}">', page, count=1)
    page = page.replace("https://pmdlang.com/web/", "https://pmdlang.com/cloud/")
    page = re.sub(r'(hreflang="[a-z-]+" href="https://pmdlang\.com(?:/[a-z]{2})?)/web/"',
                  r'\1/cloud/"', page)
    page = re.sub(r'<meta property="og:title" content="[^"]*">',
                  f'<meta property="og:title" content="{html.escape(t["title"], quote=True)} — Pmd (.pd)">', page, count=1)
    page = re.sub(r'<meta property="og:description" content="[^"]*">',
                  f'<meta property="og:description" content="{html.escape(t["desc"], quote=True)}">', page, count=1)
    page = page.replace(f'content="https://pmdlang.com{p}/web/"',
                        f'content="https://pmdlang.com{p}/cloud/"')
    # language switcher + nav
    page = re.sub(r'(data-href="(?:/[a-z]{2})?)/web/"', r'\1/cloud/"', page)
    page = page.replace(f'\n<a href="{p}/cloud/">Cloud</a>', "")
    page = page.replace(f'<a href="{p}/web/" class="active">Web</a>',
                        f'<a href="{p}/web/">Web</a>\n<a href="{p}/cloud/" class="active">Cloud</a>')
    # body
    page = re.sub(r'(<main id="main"><div class="wrap">).*?(</div></main>)',
                  lambda m: m.group(1) + "\n" + body(lang) + "\n" + m.group(2),
                  page, count=1, flags=re.S)
    # footer docs list: add Cloud after Pmd Web (as the Web page itself does)
    page = page.replace(f'<li><a href="{p}/web/">Pmd Web</a></li>',
                        f'<li><a href="{p}/web/">Pmd Web</a></li><li><a href="{p}/cloud/">Pmd Cloud</a></li>')
    return page

def patch_nav():
    """Add the Cloud nav link (after Web) to every existing page. Idempotent."""
    changed = 0
    for dirpath, _dirs, files in os.walk(ROOT):
        if "index.html" not in files and "404.html" not in files:
            continue
        for name in files:
            if not name.endswith(".html"):
                continue
            path = os.path.join(dirpath, name)
            if os.sep + "cloud" + os.sep in path:
                continue
            s = open(path).read()
            if re.search(r'<nav[^>]*>.*?/cloud/"', s, re.S):
                continue
            new, n = re.subn(r'(<a href="((?:/[a-z]{2})?)/web/"(?: class="active")?>Web</a>)',
                             r'\1\n<a href="\2/cloud/">Cloud</a>', s, count=1)
            if n:
                open(path, "w").write(new)
                changed += 1
    return changed

def patch_sitemap():
    path = os.path.join(ROOT, "sitemap.xml")
    s = open(path).read()
    if "/cloud/</loc>" in s:
        return 0
    def repl(m):
        url = m.group(1).replace("/web/", "/cloud/")
        return m.group(0) + f'\n  <url><loc>{url}</loc><lastmod>{LASTMOD}</lastmod><changefreq>weekly</changefreq></url>'
    s, n = re.subn(r'  <url><loc>(https://pmdlang\.com(?:/[a-z]{2})?/web/)</loc>.*?</url>', repl, s)
    open(path, "w").write(s)
    return n

def patch_search():
    total = 0
    for lang in LANGS:
        path = os.path.join(ROOT, "assets", f"search-{lang}.json")
        data = json.load(open(path))
        existing = [e for e in data if e["u"].endswith("/cloud/")]
        if existing:
            if "nvidia" not in existing[0].get("k", ""):
                existing[0]["k"] += " nvidia inception aws activate partner program gpu roadmap"
                json.dump(data, open(path, "w"), indent=1, ensure_ascii=False)
                total += 1
            continue
        t = T[lang]
        entry = {"t": t["title"], "d": t["desc"], "u": prefix(lang) + "/cloud/",
                 "k": "cloud aws lambda fargate app runner ec2 graviton arm64 docker terraform deploy metrics health nvidia inception aws activate partner program gpu roadmap"}
        idx = next(i for i, e in enumerate(data) if e["u"].endswith("/web/"))
        data.insert(idx + 1, entry)
        json.dump(data, open(path, "w"), indent=1, ensure_ascii=False)
        total += 1
    return total

def patch_llms():
    n = 0
    line = "- [Pmd Cloud — deploy on AWS (Lambda, Fargate, App Runner, EC2 Graviton)](https://pmdlang.com/cloud/)"
    for name in ("llms.txt", "llms-full.txt"):
        path = os.path.join(ROOT, name)
        s = open(path).read()
        if "pmdlang.com/cloud/" not in s:
            s = s.replace("- [Pmd Web — build and deploy websites](https://pmdlang.com/web/)",
                          "- [Pmd Web — build and deploy websites](https://pmdlang.com/web/)\n" + line)
            open(path, "w").write(s)
            n += 1
    # llms-full.txt: add a Cloud section before "## Full pages"
    path = os.path.join(ROOT, "llms-full.txt")
    s = open(path).read()
    if "## Pmd Cloud" not in s:
        section = """
## Pmd Cloud — AWS deployment (new in 1.0.3)

- Lambda custom runtime: `pmd new --lambda <dir>` scaffolds a function whose
  `bootstrap` executable polls the Lambda Runtime API (provided.al2023,
  arm64/Graviton or x86_64). No language runtime in the function package.
- Containers: repository Dockerfile (Pmd web server on port 8080) for
  ECS Fargate (ALB health check /health, ARM64 task platform for Graviton)
  or App Runner (x86_64 image, port 8080, health check /health).
- EC2 Graviton (t4g, Ubuntu, aarch64 Pmd) with systemd + Nginx TLS proxy.
- Terraform templates under deploy/aws/terraform/; templates under deploy/aws/.
- GET /health (JSON) and GET /metrics (text metrics) for health checks/scraping.
- Honest status: templates/scaffold are new and not yet run end-to-end against
  a live AWS account by the project; test in a sandbox account first.
- Page: https://pmdlang.com/cloud/ (12 languages); guide: docs/i18n/<lang>/aws.md
"""
        s = s.replace("\n## Full pages", section + "\n## Full pages")
        open(path, "w").write(s)
    if "NVIDIA Inception" not in s:
        s = s.replace("- Page: https://pmdlang.com/cloud/",
                      "- Cloud programs: applications to AWS Activate and NVIDIA Inception are\n"
                      "  being prepared (a plan, not a membership; Pmd is not an AWS/NVIDIA\n"
                      "  member or partner, and GPU/CUDA support is a future roadmap item).\n"
                      "- Page: https://pmdlang.com/cloud/")
        open(path, "w").write(s)
    return n

def main():
    for lang in LANGS:
        d = os.path.join(ROOT, "" if lang == "en" else lang, "cloud")
        os.makedirs(d, exist_ok=True)
        with open(os.path.join(d, "index.html"), "w") as f:
            f.write(cloud_page(lang))
        print("wrote", os.path.join(d, "index.html"))
    print("nav patched pages:", patch_nav())
    print("sitemap cloud urls added:", patch_sitemap())
    print("search indexes updated:", patch_search())
    print("llms files updated:", patch_llms())

if __name__ == "__main__":
    main()
