#!/usr/bin/env python3
"""Generate localized Privacy and Contact pages for pmdlang.com.

The pages reuse each locale's About page as the shell so navigation,
footer, metadata, structured data and the AdSense script stay consistent
with the rest of the static site. The script is idempotent: it also keeps
footer links, search indexes and the sitemap in sync.
"""

import html
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SITE = "https://pmdlang.com"
EMAIL = "thuong@pmdlang.com"
LASTMOD = "2026-12-24"
LOCALES = ["en", "vi", "zh", "ja", "ko", "ru", "de", "fr", "es", "pt", "it", "nl"]
SLUGS = ["privacy", "contact"]

CONTENT = {
    "en": {
        "privacy_title": "Privacy Policy",
        "privacy_label": "Privacy",
        "privacy_desc": "How pmdlang.com handles server logs, email, local preferences, cookies and Google AdSense advertising data.",
        "contact_title": "Contact",
        "contact_label": "Contact",
        "contact_desc": "Contact Pmd Language about the language, documentation, website, privacy, advertising or security.",
        "updated": "Effective date: December 24, 2026",
        "privacy_intro": "This policy explains what information is processed when you visit pmdlang.com, why it is processed, and the choices available to you. The site is operated by Pmd Language. Privacy questions can be sent to {email}.",
        "privacy_sections": [
            ("Information processed", "<p>pmdlang.com has no user accounts, contact form, newsletter signup or payment checkout. We therefore do not ask you to create a profile or submit payment details on this site.</p><ul><li><strong>Server and security logs.</strong> Our hosting, content-delivery and security providers may process your IP address, browser and device information, requested pages, referring page, date and time, and error or security events. This is used to deliver the site, prevent abuse, diagnose faults and protect the service.</li><li><strong>Email you send us.</strong> If you contact us, we process your email address, name if provided, message and attachments so we can read and respond to it.</li><li><strong>Local preference.</strong> The site stores your light/dark theme choice in your browser's local storage under <code>pmd-theme</code>. That preference stays on your device unless your browser or extensions sync it.</li></ul>"),
            ("Cookies and Google AdSense", "<p>This site uses Google AdSense to display advertising. Google and its advertising partners may use cookies, web beacons, device identifiers, IP address and information about your visits to this and other websites to serve, limit, measure and protect ads. Depending on your location, settings and consent choices, ads may be personalized or non-personalized.</p><p>Learn more from <a href=\"https://policies.google.com/technologies/partner-sites\">How Google uses information from sites or apps that use our services</a>, <a href=\"https://policies.google.com/privacy\">Google Privacy Policy</a> and <a href=\"https://myadcenter.google.com/\">My Ad Center</a>.</p>"),
            ("Your choices", "<p>You can block or delete cookies in your browser settings, use private browsing, and manage personalized advertising through Google's controls. Where a consent message is shown, you can accept, reject or change the available choices there. Blocking cookies or local storage may affect advertising and may prevent the site from remembering your theme.</p>"),
            ("Sharing and service providers", "<p>Information is shared only as needed with providers that host, deliver, secure or measure the site, with Google and its advertising partners for AdSense, and when disclosure is required by law or necessary to protect rights, safety or the service. We do not sell personal information for money. Some advertising-cookie activity may nevertheless be treated as “sharing” for cross-context behavioral advertising under certain privacy laws; the controls above let you limit it.</p>"),
            ("Retention and security", "<p>Server logs and correspondence are kept only for as long as reasonably needed for security, troubleshooting, legal obligations and responding to you, after which they are deleted or anonymized where practical. We use reasonable technical and organizational safeguards, but no internet service can guarantee absolute security.</p>"),
            ("Your rights", "<p>Depending on where you live, you may have rights to access, correct, delete, restrict or object to processing of your personal information, and to withdraw consent where processing relies on consent. Contact {email} to make a request. We may need to verify the request before acting on it.</p>"),
            ("External links, children and changes", "<p>Links to GitHub and other external sites are governed by those sites' own policies. This documentation site is not directed to children. We may update this policy when the site or its providers change; the effective date above will be revised and the current version will remain on this page.</p>"),
        ],
        "contact_intro": "Questions about Pmd, corrections to the documentation, website problems, privacy or advertising can be sent by email. There is no contact form, so the site does not collect form submissions.",
        "contact_sections": [
            ("Email", "<p><a class=\"btn\" href=\"mailto:{email_plain}\">{email_plain}</a></p><p>Please include the page or release concerned, what you expected, what happened, and steps to reproduce a technical problem. Do not send passwords, private keys, payment-card details or identity documents by email.</p>"),
            ("Source code and bugs", "<p>Public bug reports and feature discussions belong in the <a href=\"https://github.com/PMD-Lang/pmd/issues\">Pmd GitHub issues</a>. Website-specific corrections can be reported in the <a href=\"https://github.com/PMD-Lang/pmd-website/issues\">pmd-website GitHub issues</a>. Anything posted there is public.</p>"),
            ("Security and privacy", "<p>For a suspected security vulnerability or a privacy request, email {email} instead of opening a public issue. Include enough detail to reproduce the issue, but do not include secrets or another person's personal information.</p>"),
            ("Response", "<p>Messages are read as time allows. Pmd is an open-source project and this page does not promise a support response time or a service-level agreement.</p>"),
        ],
    },
    "vi": {
        "privacy_title": "Chính sách quyền riêng tư",
        "privacy_label": "Quyền riêng tư",
        "privacy_desc": "Cách pmdlang.com xử lý nhật ký máy chủ, email, tùy chọn cục bộ, cookie và dữ liệu quảng cáo Google AdSense.",
        "contact_title": "Liên hệ",
        "contact_label": "Liên hệ",
        "contact_desc": "Liên hệ Pmd Language về ngôn ngữ, tài liệu, website, quyền riêng tư, quảng cáo hoặc bảo mật.",
        "updated": "Ngày hiệu lực: 24 tháng 12 năm 2026",
        "privacy_intro": "Chính sách này giải thích thông tin nào được xử lý khi bạn truy cập pmdlang.com, lý do xử lý và các lựa chọn của bạn. Website do Pmd Language vận hành. Câu hỏi về quyền riêng tư có thể gửi tới {email}.",
        "privacy_sections": [
            ("Thông tin được xử lý", "<p>pmdlang.com không có tài khoản người dùng, biểu mẫu liên hệ, đăng ký bản tin hay thanh toán. Vì vậy, chúng tôi không yêu cầu bạn tạo hồ sơ hoặc gửi thông tin thanh toán trên website này.</p><ul><li><strong>Nhật ký máy chủ và bảo mật.</strong> Nhà cung cấp lưu trữ, phân phối nội dung và bảo mật có thể xử lý địa chỉ IP, thông tin trình duyệt/thiết bị, trang đã yêu cầu, trang giới thiệu, ngày giờ và sự kiện lỗi hoặc bảo mật. Dữ liệu này dùng để vận hành website, chống lạm dụng, chẩn đoán lỗi và bảo vệ dịch vụ.</li><li><strong>Email bạn gửi.</strong> Khi liên hệ, chúng tôi xử lý địa chỉ email, tên nếu bạn cung cấp, nội dung và tệp đính kèm để đọc và phản hồi.</li><li><strong>Tùy chọn cục bộ.</strong> Website lưu lựa chọn giao diện sáng/tối trong bộ nhớ cục bộ của trình duyệt với khóa <code>pmd-theme</code>. Tùy chọn này ở trên thiết bị của bạn, trừ khi trình duyệt hoặc tiện ích mở rộng đồng bộ nó.</li></ul>"),
            ("Cookie và Google AdSense", "<p>Website sử dụng Google AdSense để hiển thị quảng cáo. Google và các đối tác quảng cáo có thể dùng cookie, web beacon, mã định danh thiết bị, địa chỉ IP và thông tin về lượt truy cập của bạn tới website này hoặc website khác để phân phối, giới hạn, đo lường và bảo vệ quảng cáo. Tùy vị trí, cài đặt và lựa chọn đồng ý, quảng cáo có thể được cá nhân hóa hoặc không.</p><p>Tìm hiểu thêm tại <a href=\"https://policies.google.com/technologies/partner-sites\">Cách Google sử dụng thông tin từ các trang web hoặc ứng dụng sử dụng dịch vụ của chúng tôi</a>, <a href=\"https://policies.google.com/privacy\">Chính sách quyền riêng tư của Google</a> và <a href=\"https://myadcenter.google.com/\">Trung tâm quảng cáo của tôi</a>.</p>"),
            ("Lựa chọn của bạn", "<p>Bạn có thể chặn hoặc xóa cookie trong cài đặt trình duyệt, dùng chế độ duyệt riêng tư và quản lý quảng cáo cá nhân hóa qua công cụ của Google. Khi thông báo đồng ý được hiển thị, bạn có thể chấp nhận, từ chối hoặc thay đổi lựa chọn tại đó. Chặn cookie hoặc bộ nhớ cục bộ có thể ảnh hưởng quảng cáo và khiến website không ghi nhớ giao diện đã chọn.</p>"),
            ("Chia sẻ và nhà cung cấp dịch vụ", "<p>Thông tin chỉ được chia sẻ khi cần với nhà cung cấp lưu trữ, phân phối, bảo mật hoặc đo lường website; với Google và đối tác quảng cáo cho AdSense; và khi pháp luật yêu cầu hoặc cần bảo vệ quyền, an toàn hay dịch vụ. Chúng tôi không bán thông tin cá nhân để lấy tiền. Tuy vậy, một số hoạt động cookie quảng cáo có thể bị coi là “chia sẻ” cho quảng cáo hành vi xuyên ngữ cảnh theo một số luật quyền riêng tư; các công cụ nêu trên giúp bạn giới hạn việc này.</p>"),
            ("Lưu giữ và bảo mật", "<p>Nhật ký máy chủ và thư từ chỉ được giữ trong thời gian hợp lý cần cho bảo mật, xử lý sự cố, nghĩa vụ pháp lý và phản hồi bạn, sau đó được xóa hoặc ẩn danh khi khả thi. Chúng tôi áp dụng biện pháp kỹ thuật và tổ chức hợp lý, nhưng không dịch vụ Internet nào bảo đảm an toàn tuyệt đối.</p>"),
            ("Quyền của bạn", "<p>Tùy nơi bạn sống, bạn có thể có quyền truy cập, sửa, xóa, hạn chế hoặc phản đối việc xử lý thông tin cá nhân, và rút lại đồng ý khi việc xử lý dựa trên đồng ý. Hãy liên hệ {email} để gửi yêu cầu. Chúng tôi có thể cần xác minh yêu cầu trước khi xử lý.</p>"),
            ("Liên kết ngoài, trẻ em và thay đổi", "<p>Liên kết tới GitHub và website bên ngoài chịu chính sách riêng của các website đó. Website tài liệu này không hướng tới trẻ em. Chúng tôi có thể cập nhật chính sách khi website hoặc nhà cung cấp thay đổi; ngày hiệu lực ở trên sẽ được sửa và phiên bản hiện hành luôn nằm tại trang này.</p>"),
        ],
        "contact_intro": "Câu hỏi về Pmd, góp ý sửa tài liệu, sự cố website, quyền riêng tư hoặc quảng cáo có thể gửi qua email. Website không có biểu mẫu liên hệ nên không thu thập dữ liệu gửi qua biểu mẫu.",
        "contact_sections": [
            ("Email", "<p><a class=\"btn\" href=\"mailto:{email_plain}\">{email_plain}</a></p><p>Vui lòng nêu trang hoặc phiên bản liên quan, điều bạn kỳ vọng, điều đã xảy ra và các bước tái hiện sự cố kỹ thuật. Không gửi mật khẩu, khóa riêng, thông tin thẻ thanh toán hoặc giấy tờ tùy thân qua email.</p>"),
            ("Mã nguồn và lỗi", "<p>Báo lỗi công khai và thảo luận tính năng nên gửi tại <a href=\"https://github.com/PMD-Lang/pmd/issues\">GitHub Issues của Pmd</a>. Góp ý riêng cho website có thể gửi tại <a href=\"https://github.com/PMD-Lang/pmd-website/issues\">GitHub Issues của pmd-website</a>. Nội dung đăng tại đó là công khai.</p>"),
            ("Bảo mật và quyền riêng tư", "<p>Với lỗ hổng bảo mật nghi ngờ hoặc yêu cầu quyền riêng tư, hãy email {email} thay vì mở issue công khai. Cung cấp đủ chi tiết để tái hiện nhưng không kèm bí mật hoặc thông tin cá nhân của người khác.</p>"),
            ("Phản hồi", "<p>Thư được đọc khi có thời gian. Pmd là dự án mã nguồn mở và trang này không cam kết thời gian phản hồi hỗ trợ hay thỏa thuận mức dịch vụ.</p>"),
        ],
    },
    "zh": {
        "privacy_title": "隐私政策",
        "privacy_label": "隐私",
        "privacy_desc": "pmdlang.com 如何处理服务器日志、电子邮件、本地偏好、Cookie 和 Google AdSense 广告数据。",
        "contact_title": "联系我们",
        "contact_label": "联系",
        "contact_desc": "就语言、文档、网站、隐私、广告或安全问题联系 Pmd Language。",
        "updated": "生效日期：2026 年 12 月 24 日",
        "privacy_intro": "本政策说明您访问 pmdlang.com 时会处理哪些信息、处理原因以及您拥有的选择。本网站由 Pmd Language 运营。隐私问题可发送至 {email}。",
        "privacy_sections": [
            ("处理的信息", "<p>pmdlang.com 没有用户账户、联系表单、新闻订阅或付款结账功能。因此，我们不会要求您在本网站创建个人资料或提交付款信息。</p><ul><li><strong>服务器与安全日志。</strong>我们的托管、内容分发和安全服务提供商可能会处理您的 IP 地址、浏览器和设备信息、请求的页面、来源页面、日期时间以及错误或安全事件。这些信息用于提供网站、防止滥用、诊断故障和保护服务。</li><li><strong>您发送的电子邮件。</strong>如果您联系我们，我们会处理您的电子邮件地址、您提供的姓名、消息和附件，以便阅读并回复。</li><li><strong>本地偏好。</strong>网站会将您的浅色/深色主题选择保存在浏览器本地存储中，键名为 <code>pmd-theme</code>。除非浏览器或扩展程序进行同步，该偏好只保留在您的设备上。</li></ul>"),
            ("Cookie 与 Google AdSense", "<p>本网站使用 Google AdSense 展示广告。Google 及其广告合作伙伴可能会使用 Cookie、网络信标、设备标识符、IP 地址以及您访问本网站和其他网站的信息，以投放、限制、衡量和保护广告。根据您的位置、设置和同意选择，广告可能是个性化的，也可能是非个性化的。</p><p>详情请参阅 <a href=\"https://policies.google.com/technologies/partner-sites\">Google 如何使用来自使用我们服务的网站或应用的信息</a>、<a href=\"https://policies.google.com/privacy\">Google 隐私政策</a>和 <a href=\"https://myadcenter.google.com/\">我的广告中心</a>。</p>"),
            ("您的选择", "<p>您可以在浏览器设置中阻止或删除 Cookie，使用隐私浏览，并通过 Google 的控制工具管理个性化广告。如果网站显示同意提示，您可以在其中接受、拒绝或更改可用选择。阻止 Cookie 或本地存储可能会影响广告，也可能使网站无法记住您的主题。</p>"),
            ("共享与服务提供商", "<p>信息仅在必要时与托管、分发、保护或衡量网站的提供商共享；为 AdSense 与 Google 及其广告合作伙伴共享；以及在法律要求或为保护权利、安全或服务所必需时披露。我们不会为金钱出售个人信息。不过，根据某些隐私法律，部分广告 Cookie 活动仍可能被视为为跨情境行为广告而进行的“共享”；上述控制工具可帮助您限制此类活动。</p>"),
            ("保留与安全", "<p>服务器日志和往来邮件仅在安全、故障排查、法律义务和回复您所合理需要的期限内保留，之后会在可行时删除或匿名化。我们采取合理的技术和组织保障措施，但任何互联网服务都无法保证绝对安全。</p>"),
            ("您的权利", "<p>根据您居住地，您可能有权访问、更正、删除、限制或反对处理您的个人信息，并在处理基于同意时撤回同意。请通过 {email} 提出请求。我们可能需要在处理前核实请求。</p>"),
            ("外部链接、儿童与变更", "<p>指向 GitHub 和其他外部网站的链接受这些网站自身政策约束。本文件网站并非面向儿童。当网站或其提供商发生变化时，我们可能会更新本政策；上方生效日期将随之修订，当前版本始终发布在本页面。</p>"),
        ],
        "contact_intro": "有关 Pmd 的问题、文档更正、网站问题、隐私或广告事宜均可通过电子邮件发送。本网站没有联系表单，因此不会收集表单提交内容。",
        "contact_sections": [
            ("电子邮件", "<p><a class=\"btn\" href=\"mailto:{email_plain}\">{email_plain}</a></p><p>请说明相关页面或版本、您的预期、实际发生的情况，以及复现技术问题的步骤。请勿通过电子邮件发送密码、私钥、支付卡信息或身份证件。</p>"),
            ("源代码与缺陷", "<p>公开的缺陷报告和功能讨论应提交到 <a href=\"https://github.com/PMD-Lang/pmd/issues\">Pmd GitHub Issues</a>。网站专属更正可提交到 <a href=\"https://github.com/PMD-Lang/pmd-website/issues\">pmd-website GitHub Issues</a>。在那里发布的内容是公开的。</p>"),
            ("安全与隐私", "<p>如怀疑存在安全漏洞或需要提出隐私请求，请发送电子邮件至 {email}，不要创建公开 Issue。请提供足以复现问题的细节，但不要包含秘密或他人的个人信息。</p>"),
            ("回复", "<p>我们会在时间允许时阅读邮件。Pmd 是开源项目，本页面不承诺支持响应时间或服务级别协议。</p>"),
        ],
    },
}

CONTENT.update({
    "ja": {
        "privacy_title": "プライバシーポリシー",
        "privacy_label": "プライバシー",
        "privacy_desc": "pmdlang.com がサーバーログ、メール、ローカル設定、Cookie、Google AdSense の広告データをどのように扱うか。",
        "contact_title": "お問い合わせ",
        "contact_label": "お問い合わせ",
        "contact_desc": "言語、ドキュメント、ウェブサイト、プライバシー、広告、セキュリティについて Pmd Language へ連絡する。",
        "updated": "発効日：2026年12月24日",
        "privacy_intro": "このポリシーは、pmdlang.com を訪問したときに処理される情報、その目的、および利用できる選択肢を説明します。本サイトは Pmd Language が運営しています。プライバシーに関する質問は {email} へお送りください。",
        "privacy_sections": [
            ("処理される情報", "<p>pmdlang.com にはユーザーアカウント、問い合わせフォーム、ニュースレター登録、決済機能がありません。そのため、本サイトでプロフィールの作成や支払い情報の送信を求めることはありません。</p><ul><li><strong>サーバーおよびセキュリティログ。</strong>ホスティング、コンテンツ配信、セキュリティの各提供事業者は、IP アドレス、ブラウザーとデバイスの情報、要求されたページ、参照元ページ、日時、エラーやセキュリティイベントを処理する場合があります。これらはサイトの提供、不正利用の防止、障害診断、サービスの保護に使われます。</li><li><strong>お送りいただくメール。</strong>お問い合わせの際、返信のためにメールアドレス、任意で提供された氏名、本文、添付ファイルを処理します。</li><li><strong>ローカル設定。</strong>サイトはライト／ダークテーマの選択を、ブラウザーのローカルストレージに <code>pmd-theme</code> というキーで保存します。ブラウザーや拡張機能が同期しない限り、この設定は端末内にとどまります。</li></ul>"),
            ("Cookie と Google AdSense", "<p>本サイトは広告表示に Google AdSense を使用しています。Google とその広告パートナーは、広告の配信、制限、測定、保護のために Cookie、ウェブビーコン、デバイス識別子、IP アドレス、本サイトや他のサイトへの訪問情報を使用する場合があります。所在地、設定、同意の選択に応じて、広告はパーソナライズされる場合とされない場合があります。</p><p>詳しくは <a href=\"https://policies.google.com/technologies/partner-sites\">Google のサービスを使用するサイトやアプリから収集した情報の使用方法</a>、<a href=\"https://policies.google.com/privacy\">Google プライバシーポリシー</a>、<a href=\"https://myadcenter.google.com/\">マイ アド センター</a>をご覧ください。</p>"),
            ("選択肢", "<p>ブラウザー設定で Cookie をブロックまたは削除したり、プライベートブラウジングを使ったり、Google の管理機能でパーソナライズ広告を管理したりできます。同意メッセージが表示される場合は、そこで承諾、拒否、選択の変更ができます。Cookie やローカルストレージをブロックすると広告に影響し、テーマを記憶できない場合があります。</p>"),
            ("共有とサービス提供事業者", "<p>情報は、サイトのホスティング、配信、セキュリティ、測定を行う事業者、AdSense のための Google とその広告パートナーに必要な範囲で共有され、法令で求められる場合や権利、安全、サービスを守るために必要な場合に開示されます。私たちは金銭目的で個人情報を販売しません。ただし、一部の広告 Cookie の利用は、特定のプライバシー法でクロスコンテキスト行動広告のための「共有」とみなされる場合があります。上記の管理機能で制限できます。</p>"),
            ("保持とセキュリティ", "<p>サーバーログと通信内容は、セキュリティ、障害対応、法的義務、返信に合理的に必要な期間だけ保持し、その後、可能な場合は削除または匿名化します。合理的な技術的・組織的対策を講じていますが、インターネットサービスに絶対的な安全はありません。</p>"),
            ("あなたの権利", "<p>居住地によっては、個人情報へのアクセス、訂正、削除、処理の制限または異議申し立て、同意に基づく処理の同意撤回の権利があります。請求は {email} へお送りください。対応前に本人確認が必要な場合があります。</p>"),
            ("外部リンク、子ども、変更", "<p>GitHub など外部サイトへのリンクは、各サイトのポリシーに従います。本ドキュメントサイトは子どもを対象としていません。サイトや提供事業者が変わる場合、本ポリシーを更新することがあります。その際は上記の発効日を変更し、最新版をこのページに掲載します。</p>"),
        ],
        "contact_intro": "Pmd に関する質問、ドキュメントの訂正、ウェブサイトの問題、プライバシーや広告についてはメールでご連絡ください。問い合わせフォームはないため、フォーム送信内容を収集しません。",
        "contact_sections": [
            ("メール", "<p><a class=\"btn\" href=\"mailto:{email_plain}\">{email_plain}</a></p><p>関係するページまたはリリース、期待した動作、実際に起きたこと、技術的問題の再現手順を含めてください。パスワード、秘密鍵、支払いカード情報、身分証明書はメールで送らないでください。</p>"),
            ("ソースコードと不具合", "<p>公開の不具合報告や機能の議論は <a href=\"https://github.com/PMD-Lang/pmd/issues\">Pmd の GitHub Issues</a> へ、ウェブサイト固有の訂正は <a href=\"https://github.com/PMD-Lang/pmd-website/issues\">pmd-website の GitHub Issues</a> へお願いします。そこへの投稿は公開されます。</p>"),
            ("セキュリティとプライバシー", "<p>セキュリティ脆弱性の疑いやプライバシー請求は、公開 Issue ではなく {email} へメールしてください。再現に必要な詳細を含め、秘密情報や他人の個人情報は含めないでください。</p>"),
            ("返信について", "<p>メールは時間の許す範囲で確認します。Pmd はオープンソースプロジェクトであり、このページはサポート応答時間やサービスレベル契約を約束するものではありません。</p>"),
        ],
    },
    "ko": {
        "privacy_title": "개인정보 처리방침",
        "privacy_label": "개인정보",
        "privacy_desc": "pmdlang.com이 서버 로그, 이메일, 로컬 환경설정, 쿠키 및 Google AdSense 광고 데이터를 처리하는 방식입니다.",
        "contact_title": "문의",
        "contact_label": "문의",
        "contact_desc": "언어, 문서, 웹사이트, 개인정보, 광고 또는 보안에 관해 Pmd Language에 문의하세요.",
        "updated": "시행일: 2026년 12월 24일",
        "privacy_intro": "이 방침은 pmdlang.com을 방문할 때 처리되는 정보, 처리 이유 및 선택할 수 있는 옵션을 설명합니다. 이 사이트는 Pmd Language가 운영합니다. 개인정보 관련 문의는 {email}로 보내 주세요.",
        "privacy_sections": [
            ("처리되는 정보", "<p>pmdlang.com에는 사용자 계정, 문의 양식, 뉴스레터 신청 또는 결제 기능이 없습니다. 따라서 이 사이트에서 프로필을 만들거나 결제 정보를 제출하도록 요청하지 않습니다.</p><ul><li><strong>서버 및 보안 로그.</strong>호스팅, 콘텐츠 전송 및 보안 제공업체는 IP 주소, 브라우저와 기기 정보, 요청한 페이지, 유입 페이지, 날짜와 시간, 오류 또는 보안 이벤트를 처리할 수 있습니다. 이는 사이트 제공, 남용 방지, 장애 진단 및 서비스 보호에 사용됩니다.</li><li><strong>보내 주신 이메일.</strong>문의하시면 읽고 답변하기 위해 이메일 주소, 제공한 이름, 메시지 및 첨부파일을 처리합니다.</li><li><strong>로컬 환경설정.</strong>사이트는 밝은/어두운 테마 선택을 브라우저 로컬 저장소에 <code>pmd-theme</code> 키로 저장합니다. 브라우저나 확장 프로그램이 동기화하지 않는 한 이 설정은 기기에만 남습니다.</li></ul>"),
            ("쿠키와 Google AdSense", "<p>이 사이트는 광고 표시에 Google AdSense를 사용합니다. Google과 광고 파트너는 광고 게재, 제한, 측정 및 보호를 위해 쿠키, 웹 비콘, 기기 식별자, IP 주소, 이 사이트와 다른 사이트 방문 정보를 사용할 수 있습니다. 위치, 설정 및 동의 선택에 따라 광고가 개인 맞춤 설정될 수도 있고 그렇지 않을 수도 있습니다.</p><p>자세한 내용은 <a href=\"https://policies.google.com/technologies/partner-sites\">Google 서비스를 사용하는 사이트나 앱에서 수집한 정보를 Google이 사용하는 방식</a>, <a href=\"https://policies.google.com/privacy\">Google 개인정보처리방침</a>, <a href=\"https://myadcenter.google.com/\">내 광고 센터</a>를 참조하세요.</p>"),
            ("선택권", "<p>브라우저 설정에서 쿠키를 차단하거나 삭제하고, 비공개 브라우징을 사용하며, Google의 관리 도구를 통해 맞춤 광고를 관리할 수 있습니다. 동의 메시지가 표시되면 그곳에서 수락, 거부 또는 선택 변경을 할 수 있습니다. 쿠키나 로컬 저장소를 차단하면 광고에 영향을 주고 테마를 기억하지 못할 수 있습니다.</p>"),
            ("공유 및 서비스 제공업체", "<p>정보는 사이트 호스팅, 전송, 보안 또는 측정을 담당하는 제공업체, AdSense를 위한 Google과 광고 파트너에게 필요한 범위에서만 공유되며, 법률상 요구되거나 권리, 안전 또는 서비스를 보호하기 위해 필요한 경우 공개됩니다. 우리는 금전적 대가로 개인정보를 판매하지 않습니다. 다만 일부 광고 쿠키 활동은 특정 개인정보 법률상 교차 맥락 행동 광고를 위한 “공유”로 간주될 수 있으며, 위의 관리 도구로 제한할 수 있습니다.</p>"),
            ("보관 및 보안", "<p>서버 로그와 서신은 보안, 문제 해결, 법적 의무 및 답변에 합리적으로 필요한 기간만 보관한 뒤 가능한 경우 삭제하거나 익명화합니다. 합리적인 기술적·조직적 보호조치를 사용하지만 어떤 인터넷 서비스도 절대적인 보안을 보장할 수는 없습니다.</p>"),
            ("귀하의 권리", "<p>거주 지역에 따라 개인정보 열람, 정정, 삭제, 처리 제한 또는 반대, 동의에 기반한 처리의 동의 철회 권리가 있을 수 있습니다. 요청은 {email}로 보내 주세요. 처리 전에 요청 확인이 필요할 수 있습니다.</p>"),
            ("외부 링크, 아동 및 변경", "<p>GitHub 및 기타 외부 사이트 링크는 해당 사이트의 정책을 따릅니다. 이 문서 사이트는 아동을 대상으로 하지 않습니다. 사이트나 제공업체가 변경되면 이 방침을 업데이트할 수 있으며, 위 시행일을 수정하고 최신 버전을 이 페이지에 게시합니다.</p>"),
        ],
        "contact_intro": "Pmd 관련 질문, 문서 수정, 웹사이트 문제, 개인정보 또는 광고 문의는 이메일로 보내 주세요. 문의 양식이 없으므로 양식 제출 내용을 수집하지 않습니다.",
        "contact_sections": [
            ("이메일", "<p><a class=\"btn\" href=\"mailto:{email_plain}\">{email_plain}</a></p><p>관련 페이지나 릴리스, 기대한 결과, 실제 발생한 일, 기술 문제 재현 단계를 포함해 주세요. 비밀번호, 개인 키, 결제 카드 정보 또는 신분증은 이메일로 보내지 마세요.</p>"),
            ("소스 코드와 버그", "<p>공개 버그 보고와 기능 논의는 <a href=\"https://github.com/PMD-Lang/pmd/issues\">Pmd GitHub Issues</a>에, 웹사이트 관련 수정은 <a href=\"https://github.com/PMD-Lang/pmd-website/issues\">pmd-website GitHub Issues</a>에 제출해 주세요. 그곳에 게시한 내용은 공개됩니다.</p>"),
            ("보안 및 개인정보", "<p>보안 취약점이 의심되거나 개인정보 요청이 있으면 공개 Issue 대신 {email}로 이메일을 보내 주세요. 재현에 필요한 세부 정보는 포함하되 비밀 정보나 타인의 개인정보는 포함하지 마세요.</p>"),
            ("답변", "<p>메일은 시간이 허용하는 범위에서 확인합니다. Pmd는 오픈 소스 프로젝트이며 이 페이지는 지원 응답 시간이나 서비스 수준 계약을 약속하지 않습니다.</p>"),
        ],
    },
    "ru": {
        "privacy_title": "Политика конфиденциальности",
        "privacy_label": "Конфиденциальность",
        "privacy_desc": "Как pmdlang.com обрабатывает журналы сервера, электронную почту, локальные настройки, файлы cookie и рекламные данные Google AdSense.",
        "contact_title": "Контакты",
        "contact_label": "Контакты",
        "contact_desc": "Связаться с Pmd Language по вопросам языка, документации, сайта, конфиденциальности, рекламы или безопасности.",
        "updated": "Дата вступления в силу: 24 декабря 2026 г.",
        "privacy_intro": "Эта политика объясняет, какая информация обрабатывается при посещении pmdlang.com, зачем она обрабатывается и какие у вас есть варианты. Сайт управляется Pmd Language. Вопросы о конфиденциальности можно отправлять на {email}.",
        "privacy_sections": [
            ("Обрабатываемая информация", "<p>На pmdlang.com нет учетных записей, формы обратной связи, подписки на рассылку или оплаты. Поэтому мы не просим создавать профиль или отправлять платежные данные на этом сайте.</p><ul><li><strong>Журналы сервера и безопасности.</strong>Провайдеры хостинга, доставки контента и безопасности могут обрабатывать IP-адрес, сведения о браузере и устройстве, запрошенные страницы, страницу перехода, дату и время, а также события ошибок или безопасности. Это используется для работы сайта, предотвращения злоупотреблений, диагностики и защиты сервиса.</li><li><strong>Ваши письма.</strong>Если вы связываетесь с нами, мы обрабатываем адрес электронной почты, указанное имя, сообщение и вложения, чтобы прочитать и ответить.</li><li><strong>Локальная настройка.</strong>Сайт сохраняет выбор светлой или темной темы в локальном хранилище браузера под ключом <code>pmd-theme</code>. Настройка остается на устройстве, если браузер или расширения ее не синхронизируют.</li></ul>"),
            ("Файлы cookie и Google AdSense", "<p>Сайт использует Google AdSense для показа рекламы. Google и его рекламные партнеры могут использовать файлы cookie, веб-маяки, идентификаторы устройств, IP-адрес и сведения о посещениях этого и других сайтов для показа, ограничения, измерения и защиты рекламы. В зависимости от местоположения, настроек и согласия реклама может быть персонализированной или неперсонализированной.</p><p>Подробнее: <a href=\"https://policies.google.com/technologies/partner-sites\">как Google использует информацию с сайтов и приложений, использующих его сервисы</a>, <a href=\"https://policies.google.com/privacy\">политика конфиденциальности Google</a> и <a href=\"https://myadcenter.google.com/\">Мой рекламный центр</a>.</p>"),
            ("Ваш выбор", "<p>Вы можете блокировать или удалять cookie в настройках браузера, использовать приватный режим и управлять персонализированной рекламой средствами Google. Если показывается сообщение о согласии, там можно принять, отклонить или изменить доступные варианты. Блокировка cookie или локального хранилища может повлиять на рекламу и запоминание темы.</p>"),
            ("Передача и поставщики услуг", "<p>Информация передается только при необходимости поставщикам хостинга, доставки, безопасности и измерений, Google и его рекламным партнерам для AdSense, а также раскрывается, когда этого требует закон или необходимо защитить права, безопасность или сервис. Мы не продаем персональные данные за деньги. Тем не менее часть рекламных cookie может считаться «передачей» для межконтекстной поведенческой рекламы по некоторым законам; указанные выше средства позволяют ограничить ее.</p>"),
            ("Хранение и безопасность", "<p>Журналы сервера и переписка хранятся только столько, сколько разумно необходимо для безопасности, устранения неполадок, юридических обязанностей и ответа вам, после чего удаляются или обезличиваются, когда это практически возможно. Мы применяем разумные технические и организационные меры, но ни один интернет-сервис не гарантирует абсолютную безопасность.</p>"),
            ("Ваши права", "<p>В зависимости от места проживания вы можете иметь права на доступ, исправление, удаление, ограничение или возражение против обработки персональных данных, а также на отзыв согласия, если обработка основана на согласии. Направляйте запрос на {email}. Перед исполнением может потребоваться проверка запроса.</p>"),
            ("Внешние ссылки, дети и изменения", "<p>Ссылки на GitHub и другие внешние сайты регулируются политиками этих сайтов. Этот сайт документации не предназначен для детей. Мы можем обновлять политику при изменении сайта или поставщиков; дата вступления в силу выше будет изменена, а актуальная версия останется на этой странице.</p>"),
        ],
        "contact_intro": "Вопросы о Pmd, исправления документации, проблемы сайта, конфиденциальность или реклама — напишите по электронной почте. Формы обратной связи нет, поэтому отправки через форму не собираются.",
        "contact_sections": [
            ("Электронная почта", "<p><a class=\"btn\" href=\"mailto:{email_plain}\">{email_plain}</a></p><p>Укажите страницу или выпуск, ожидаемый результат, что произошло и шаги воспроизведения технической проблемы. Не отправляйте по почте пароли, закрытые ключи, данные платежных карт или документы, удостоверяющие личность.</p>"),
            ("Исходный код и ошибки", "<p>Публичные сообщения об ошибках и обсуждение функций — в <a href=\"https://github.com/PMD-Lang/pmd/issues\">GitHub Issues проекта Pmd</a>. Исправления сайта — в <a href=\"https://github.com/PMD-Lang/pmd-website/issues\">GitHub Issues pmd-website</a>. Все опубликованное там доступно публично.</p>"),
            ("Безопасность и конфиденциальность", "<p>При подозрении на уязвимость или по запросу о конфиденциальности пишите на {email}, а не создавайте публичный Issue. Дайте достаточно деталей для воспроизведения, но не включайте секреты или чужие персональные данные.</p>"),
            ("Ответ", "<p>Письма читаются по мере возможности. Pmd — проект с открытым исходным кодом, и эта страница не обещает срок ответа поддержки или соглашение об уровне обслуживания.</p>"),
        ],
    },
})

CONTENT.update({
    "de": {
        "privacy_title": "Datenschutzerklärung",
        "privacy_label": "Datenschutz",
        "privacy_desc": "Wie pmdlang.com Serverprotokolle, E-Mails, lokale Einstellungen, Cookies und Werbedaten von Google AdSense verarbeitet.",
        "contact_title": "Kontakt",
        "contact_label": "Kontakt",
        "contact_desc": "Kontakt zu Pmd Language wegen Sprache, Dokumentation, Website, Datenschutz, Werbung oder Sicherheit.",
        "updated": "Gültig ab: 24. Dezember 2026",
        "privacy_intro": "Diese Erklärung beschreibt, welche Informationen beim Besuch von pmdlang.com verarbeitet werden, warum dies geschieht und welche Wahlmöglichkeiten Sie haben. Die Website wird von Pmd Language betrieben. Datenschutzfragen können an {email} gesendet werden.",
        "privacy_sections": [
            ("Verarbeitete Informationen", "<p>pmdlang.com hat keine Benutzerkonten, kein Kontaktformular, keinen Newsletter und keine Zahlungsabwicklung. Wir bitten Sie daher nicht, auf dieser Website ein Profil anzulegen oder Zahlungsdaten zu übermitteln.</p><ul><li><strong>Server- und Sicherheitsprotokolle.</strong>Anbieter für Hosting, Inhaltsauslieferung und Sicherheit können IP-Adresse, Browser- und Geräteinformationen, aufgerufene Seiten, Referrer, Datum und Uhrzeit sowie Fehler- oder Sicherheitsereignisse verarbeiten. Dies dient der Bereitstellung der Website, Missbrauchsverhinderung, Fehlerdiagnose und dem Schutz des Dienstes.</li><li><strong>Ihre E-Mails.</strong>Wenn Sie uns kontaktieren, verarbeiten wir E-Mail-Adresse, angegebenen Namen, Nachricht und Anhänge, um sie zu lesen und zu beantworten.</li><li><strong>Lokale Einstellung.</strong>Die Website speichert die Wahl des hellen oder dunklen Designs im lokalen Speicher des Browsers unter <code>pmd-theme</code>. Diese Einstellung bleibt auf Ihrem Gerät, sofern Browser oder Erweiterungen sie nicht synchronisieren.</li></ul>"),
            ("Cookies und Google AdSense", "<p>Diese Website nutzt Google AdSense zur Anzeige von Werbung. Google und seine Werbepartner können Cookies, Web-Beacons, Gerätekennungen, IP-Adressen und Informationen über Besuche auf dieser und anderen Websites verwenden, um Werbung auszuliefern, zu begrenzen, zu messen und zu schützen. Je nach Standort, Einstellungen und Einwilligung kann Werbung personalisiert oder nicht personalisiert sein.</p><p>Mehr dazu: <a href=\"https://policies.google.com/technologies/partner-sites\">Wie Google Informationen von Websites oder Apps nutzt, die unsere Dienste verwenden</a>, <a href=\"https://policies.google.com/privacy\">Datenschutzerklärung von Google</a> und <a href=\"https://myadcenter.google.com/\">Mein Anzeigen-Center</a>.</p>"),
            ("Ihre Wahlmöglichkeiten", "<p>Sie können Cookies in den Browsereinstellungen blockieren oder löschen, privates Surfen verwenden und personalisierte Werbung über Googles Steuerungen verwalten. Wird eine Einwilligungsnachricht angezeigt, können Sie dort annehmen, ablehnen oder verfügbare Optionen ändern. Das Blockieren von Cookies oder lokalem Speicher kann Werbung beeinflussen und verhindern, dass Ihr Design gespeichert wird.</p>"),
            ("Weitergabe und Dienstleister", "<p>Informationen werden nur soweit nötig an Anbieter für Hosting, Auslieferung, Sicherheit oder Messung, an Google und seine Werbepartner für AdSense weitergegeben und offengelegt, wenn dies gesetzlich erforderlich oder zum Schutz von Rechten, Sicherheit oder Dienst nötig ist. Wir verkaufen keine personenbezogenen Daten gegen Geld. Manche Werbe-Cookie-Aktivitäten können nach bestimmten Datenschutzgesetzen dennoch als „Weitergabe“ für kontextübergreifende verhaltensbasierte Werbung gelten; mit den oben genannten Steuerungen können Sie dies begrenzen.</p>"),
            ("Speicherung und Sicherheit", "<p>Serverprotokolle und Korrespondenz werden nur so lange aufbewahrt, wie es für Sicherheit, Fehlerbehebung, rechtliche Pflichten und Antworten vernünftigerweise erforderlich ist; danach werden sie gelöscht oder, soweit praktikabel, anonymisiert. Wir nutzen angemessene technische und organisatorische Schutzmaßnahmen, aber kein Internetdienst kann absolute Sicherheit garantieren.</p>"),
            ("Ihre Rechte", "<p>Je nach Wohnort können Sie Rechte auf Auskunft, Berichtigung, Löschung, Einschränkung oder Widerspruch gegen die Verarbeitung sowie Widerruf einer Einwilligung haben. Senden Sie Anfragen an {email}. Vor der Bearbeitung kann eine Überprüfung erforderlich sein.</p>"),
            ("Externe Links, Kinder und Änderungen", "<p>Links zu GitHub und anderen externen Websites unterliegen deren eigenen Richtlinien. Diese Dokumentationswebsite richtet sich nicht an Kinder. Wir können diese Erklärung bei Änderungen der Website oder Anbieter aktualisieren; das Datum oben wird angepasst und die aktuelle Fassung bleibt auf dieser Seite.</p>"),
        ],
        "contact_intro": "Fragen zu Pmd, Korrekturen der Dokumentation, Websiteprobleme, Datenschutz oder Werbung können per E-Mail gesendet werden. Es gibt kein Kontaktformular, daher werden keine Formularübermittlungen gesammelt.",
        "contact_sections": [
            ("E-Mail", "<p><a class=\"btn\" href=\"mailto:{email_plain}\">{email_plain}</a></p><p>Bitte nennen Sie die betroffene Seite oder Version, Ihre Erwartung, das tatsächliche Verhalten und Schritte zur Reproduktion eines technischen Problems. Senden Sie keine Passwörter, privaten Schlüssel, Zahlungskartendaten oder Ausweisdokumente per E-Mail.</p>"),
            ("Quellcode und Fehler", "<p>Öffentliche Fehlerberichte und Funktionsdiskussionen gehören in die <a href=\"https://github.com/PMD-Lang/pmd/issues\">GitHub Issues von Pmd</a>. Website-Korrekturen können in den <a href=\"https://github.com/PMD-Lang/pmd-website/issues\">GitHub Issues von pmd-website</a> gemeldet werden. Dort veröffentlichte Inhalte sind öffentlich.</p>"),
            ("Sicherheit und Datenschutz", "<p>Bei einer vermuteten Sicherheitslücke oder Datenschutzanfrage schreiben Sie an {email}, statt ein öffentliches Issue zu öffnen. Geben Sie genügend Details zur Reproduktion an, aber keine Geheimnisse oder personenbezogenen Daten anderer.</p>"),
            ("Antwort", "<p>Nachrichten werden gelesen, soweit es die Zeit erlaubt. Pmd ist ein Open-Source-Projekt; diese Seite verspricht keine Support-Antwortzeit und kein Service-Level-Agreement.</p>"),
        ],
    },
    "fr": {
        "privacy_title": "Politique de confidentialité",
        "privacy_label": "Confidentialité",
        "privacy_desc": "Comment pmdlang.com traite les journaux serveur, les e-mails, les préférences locales, les cookies et les données publicitaires Google AdSense.",
        "contact_title": "Contact",
        "contact_label": "Contact",
        "contact_desc": "Contacter Pmd Language au sujet du langage, de la documentation, du site, de la confidentialité, de la publicité ou de la sécurité.",
        "updated": "Date d’entrée en vigueur : 24 décembre 2026",
        "privacy_intro": "Cette politique explique quelles informations sont traitées lorsque vous visitez pmdlang.com, pourquoi elles le sont et les choix dont vous disposez. Le site est exploité par Pmd Language. Les questions de confidentialité peuvent être envoyées à {email}.",
        "privacy_sections": [
            ("Informations traitées", "<p>pmdlang.com ne propose ni comptes utilisateurs, ni formulaire de contact, ni newsletter, ni paiement. Nous ne vous demandons donc pas de créer un profil ou d’envoyer des données de paiement sur ce site.</p><ul><li><strong>Journaux serveur et de sécurité.</strong>Nos prestataires d’hébergement, de diffusion de contenu et de sécurité peuvent traiter votre adresse IP, les informations du navigateur et de l’appareil, les pages demandées, la page d’origine, la date et l’heure, ainsi que les erreurs ou événements de sécurité. Cela sert à fournir le site, prévenir les abus, diagnostiquer les pannes et protéger le service.</li><li><strong>E-mails envoyés.</strong>Si vous nous contactez, nous traitons votre adresse e-mail, le nom fourni, le message et les pièces jointes afin de les lire et d’y répondre.</li><li><strong>Préférence locale.</strong>Le site enregistre votre choix de thème clair ou sombre dans le stockage local du navigateur sous la clé <code>pmd-theme</code>. Cette préférence reste sur votre appareil, sauf synchronisation par le navigateur ou des extensions.</li></ul>"),
            ("Cookies et Google AdSense", "<p>Ce site utilise Google AdSense pour afficher de la publicité. Google et ses partenaires publicitaires peuvent utiliser des cookies, balises web, identifiants d’appareil, l’adresse IP et des informations sur vos visites de ce site et d’autres sites pour diffuser, limiter, mesurer et protéger les annonces. Selon votre localisation, vos réglages et vos choix de consentement, les annonces peuvent être personnalisées ou non.</p><p>En savoir plus : <a href=\"https://policies.google.com/technologies/partner-sites\">comment Google utilise les informations provenant de sites ou d’applications qui utilisent nos services</a>, <a href=\"https://policies.google.com/privacy\">politique de confidentialité de Google</a> et <a href=\"https://myadcenter.google.com/\">Mon centre publicitaire</a>.</p>"),
            ("Vos choix", "<p>Vous pouvez bloquer ou supprimer les cookies dans les réglages du navigateur, utiliser la navigation privée et gérer la publicité personnalisée via les contrôles de Google. Lorsqu’un message de consentement s’affiche, vous pouvez y accepter, refuser ou modifier les choix disponibles. Bloquer les cookies ou le stockage local peut affecter la publicité et empêcher le site de mémoriser votre thème.</p>"),
            ("Partage et prestataires", "<p>Les informations ne sont partagées que si nécessaire avec les prestataires qui hébergent, diffusent, sécurisent ou mesurent le site, avec Google et ses partenaires publicitaires pour AdSense, et divulguées lorsque la loi l’exige ou pour protéger des droits, la sécurité ou le service. Nous ne vendons pas de données personnelles contre de l’argent. Certaines activités de cookies publicitaires peuvent néanmoins être considérées comme un « partage » pour la publicité comportementale intercontextuelle selon certaines lois ; les contrôles ci-dessus permettent de les limiter.</p>"),
            ("Conservation et sécurité", "<p>Les journaux serveur et la correspondance ne sont conservés que le temps raisonnablement nécessaire à la sécurité, au dépannage, aux obligations légales et aux réponses, puis supprimés ou anonymisés lorsque c’est possible. Nous appliquons des mesures techniques et organisationnelles raisonnables, mais aucun service Internet ne peut garantir une sécurité absolue.</p>"),
            ("Vos droits", "<p>Selon votre lieu de résidence, vous pouvez avoir le droit d’accéder à vos données personnelles, de les corriger, de les supprimer, de limiter ou de vous opposer à leur traitement, et de retirer votre consentement lorsque le traitement repose dessus. Envoyez votre demande à {email}. Une vérification peut être nécessaire avant traitement.</p>"),
            ("Liens externes, enfants et modifications", "<p>Les liens vers GitHub et d’autres sites externes sont régis par leurs propres politiques. Ce site de documentation ne s’adresse pas aux enfants. Nous pouvons mettre à jour cette politique lorsque le site ou ses prestataires changent ; la date ci-dessus sera révisée et la version actuelle restera sur cette page.</p>"),
        ],
        "contact_intro": "Les questions sur Pmd, corrections de documentation, problèmes du site, questions de confidentialité ou de publicité peuvent être envoyées par e-mail. Il n’y a pas de formulaire de contact, donc aucune soumission de formulaire n’est collectée.",
        "contact_sections": [
            ("E-mail", "<p><a class=\"btn\" href=\"mailto:{email_plain}\">{email_plain}</a></p><p>Indiquez la page ou la version concernée, le résultat attendu, ce qui s’est produit et les étapes pour reproduire un problème technique. N’envoyez pas de mots de passe, clés privées, données de carte de paiement ou pièces d’identité par e-mail.</p>"),
            ("Code source et bogues", "<p>Les rapports de bogues publics et discussions de fonctionnalités vont dans les <a href=\"https://github.com/PMD-Lang/pmd/issues\">issues GitHub de Pmd</a>. Les corrections propres au site peuvent être signalées dans les <a href=\"https://github.com/PMD-Lang/pmd-website/issues\">issues GitHub de pmd-website</a>. Tout ce qui y est publié est public.</p>"),
            ("Sécurité et confidentialité", "<p>Pour une vulnérabilité présumée ou une demande de confidentialité, écrivez à {email} plutôt que d’ouvrir une issue publique. Donnez assez de détails pour reproduire le problème, sans secrets ni données personnelles d’autrui.</p>"),
            ("Réponse", "<p>Les messages sont lus selon le temps disponible. Pmd est un projet open source et cette page ne promet ni délai de réponse du support ni accord de niveau de service.</p>"),
        ],
    },
    "es": {
        "privacy_title": "Política de privacidad",
        "privacy_label": "Privacidad",
        "privacy_desc": "Cómo pmdlang.com trata los registros del servidor, el correo, las preferencias locales, las cookies y los datos publicitarios de Google AdSense.",
        "contact_title": "Contacto",
        "contact_label": "Contacto",
        "contact_desc": "Contactar con Pmd Language sobre el lenguaje, la documentación, el sitio, la privacidad, la publicidad o la seguridad.",
        "updated": "Fecha de vigencia: 24 de diciembre de 2026",
        "privacy_intro": "Esta política explica qué información se procesa cuando visitas pmdlang.com, por qué se procesa y qué opciones tienes. El sitio lo opera Pmd Language. Las preguntas de privacidad pueden enviarse a {email}.",
        "privacy_sections": [
            ("Información procesada", "<p>pmdlang.com no tiene cuentas de usuario, formulario de contacto, boletín ni pago. Por tanto, no te pedimos crear un perfil ni enviar datos de pago en este sitio.</p><ul><li><strong>Registros del servidor y de seguridad.</strong>Los proveedores de alojamiento, distribución de contenido y seguridad pueden procesar tu dirección IP, información del navegador y dispositivo, páginas solicitadas, página de origen, fecha y hora, y eventos de error o seguridad. Esto se usa para ofrecer el sitio, prevenir abusos, diagnosticar fallos y proteger el servicio.</li><li><strong>Correo que nos envías.</strong>Si nos contactas, procesamos tu dirección de correo, nombre si lo facilitas, mensaje y adjuntos para leerlo y responder.</li><li><strong>Preferencia local.</strong>El sitio guarda tu elección de tema claro u oscuro en el almacenamiento local del navegador con la clave <code>pmd-theme</code>. Esa preferencia permanece en tu dispositivo salvo que el navegador o las extensiones la sincronicen.</li></ul>"),
            ("Cookies y Google AdSense", "<p>Este sitio usa Google AdSense para mostrar publicidad. Google y sus socios publicitarios pueden usar cookies, balizas web, identificadores de dispositivo, dirección IP e información sobre tus visitas a este y otros sitios para servir, limitar, medir y proteger anuncios. Según tu ubicación, ajustes y consentimiento, los anuncios pueden ser personalizados o no.</p><p>Más información: <a href=\"https://policies.google.com/technologies/partner-sites\">cómo usa Google la información de sitios o aplicaciones que utilizan nuestros servicios</a>, <a href=\"https://policies.google.com/privacy\">política de privacidad de Google</a> y <a href=\"https://myadcenter.google.com/\">Mi centro de anuncios</a>.</p>"),
            ("Tus opciones", "<p>Puedes bloquear o eliminar cookies en los ajustes del navegador, usar navegación privada y gestionar la publicidad personalizada con los controles de Google. Cuando se muestre un mensaje de consentimiento, podrás aceptar, rechazar o cambiar las opciones disponibles. Bloquear cookies o almacenamiento local puede afectar a la publicidad e impedir que el sitio recuerde tu tema.</p>"),
            ("Compartición y proveedores", "<p>La información solo se comparte cuando es necesario con proveedores que alojan, distribuyen, protegen o miden el sitio, con Google y sus socios publicitarios para AdSense, y se divulga cuando lo exige la ley o es necesario para proteger derechos, seguridad o el servicio. No vendemos información personal por dinero. No obstante, cierta actividad de cookies publicitarias puede considerarse «compartición» para publicidad conductual entre contextos según algunas leyes; los controles anteriores permiten limitarla.</p>"),
            ("Conservación y seguridad", "<p>Los registros del servidor y la correspondencia se conservan solo el tiempo razonablemente necesario para seguridad, resolución de problemas, obligaciones legales y responderte; después se eliminan o anonimizan cuando es práctico. Usamos medidas técnicas y organizativas razonables, pero ningún servicio de Internet puede garantizar seguridad absoluta.</p>"),
            ("Tus derechos", "<p>Según dónde vivas, puedes tener derechos de acceso, corrección, eliminación, limitación u oposición al tratamiento de tu información personal, y de retirar el consentimiento cuando el tratamiento se base en él. Envía tu solicitud a {email}. Puede ser necesario verificarla antes de actuar.</p>"),
            ("Enlaces externos, menores y cambios", "<p>Los enlaces a GitHub y otros sitios externos se rigen por sus propias políticas. Este sitio de documentación no está dirigido a menores. Podemos actualizar esta política cuando cambien el sitio o sus proveedores; se revisará la fecha anterior y la versión vigente permanecerá en esta página.</p>"),
        ],
        "contact_intro": "Las preguntas sobre Pmd, correcciones de documentación, problemas del sitio, privacidad o publicidad pueden enviarse por correo. No hay formulario de contacto, así que no se recopilan envíos de formularios.",
        "contact_sections": [
            ("Correo electrónico", "<p><a class=\"btn\" href=\"mailto:{email_plain}\">{email_plain}</a></p><p>Incluye la página o versión afectada, lo que esperabas, lo que ocurrió y los pasos para reproducir un problema técnico. No envíes contraseñas, claves privadas, datos de tarjetas de pago ni documentos de identidad por correo.</p>"),
            ("Código fuente y errores", "<p>Los informes públicos de errores y debates de funciones van en los <a href=\"https://github.com/PMD-Lang/pmd/issues\">issues de GitHub de Pmd</a>. Las correcciones del sitio pueden informarse en los <a href=\"https://github.com/PMD-Lang/pmd-website/issues\">issues de GitHub de pmd-website</a>. Todo lo publicado allí es público.</p>"),
            ("Seguridad y privacidad", "<p>Para una posible vulnerabilidad o una solicitud de privacidad, escribe a {email} en lugar de abrir un issue público. Incluye detalle suficiente para reproducir el problema, sin secretos ni información personal de otra persona.</p>"),
            ("Respuesta", "<p>Los mensajes se leen según el tiempo disponible. Pmd es un proyecto de código abierto y esta página no promete un plazo de respuesta de soporte ni un acuerdo de nivel de servicio.</p>"),
        ],
    },
})

CONTENT.update({
    "pt": {
        "privacy_title": "Política de privacidade",
        "privacy_label": "Privacidade",
        "privacy_desc": "Como o pmdlang.com trata registros do servidor, e-mail, preferências locais, cookies e dados de publicidade do Google AdSense.",
        "contact_title": "Contato",
        "contact_label": "Contato",
        "contact_desc": "Fale com a Pmd Language sobre a linguagem, documentação, site, privacidade, publicidade ou segurança.",
        "updated": "Data de vigência: 24 de dezembro de 2026",
        "privacy_intro": "Esta política explica quais informações são processadas quando você visita pmdlang.com, por que são processadas e quais escolhas você tem. O site é operado pela Pmd Language. Perguntas sobre privacidade podem ser enviadas para {email}.",
        "privacy_sections": [
            ("Informações processadas", "<p>O pmdlang.com não tem contas de usuário, formulário de contato, newsletter ou pagamento. Portanto, não pedimos que você crie um perfil nem envie dados de pagamento neste site.</p><ul><li><strong>Registros do servidor e de segurança.</strong>Provedores de hospedagem, distribuição de conteúdo e segurança podem processar seu endereço IP, informações do navegador e dispositivo, páginas solicitadas, página de origem, data e hora e eventos de erro ou segurança. Isso é usado para entregar o site, evitar abusos, diagnosticar falhas e proteger o serviço.</li><li><strong>E-mails enviados.</strong>Se você entrar em contato, processamos seu endereço de e-mail, nome se fornecido, mensagem e anexos para ler e responder.</li><li><strong>Preferência local.</strong>O site guarda sua escolha de tema claro ou escuro no armazenamento local do navegador com a chave <code>pmd-theme</code>. Essa preferência fica no seu dispositivo, salvo sincronização pelo navegador ou extensões.</li></ul>"),
            ("Cookies e Google AdSense", "<p>Este site usa o Google AdSense para exibir publicidade. O Google e seus parceiros de publicidade podem usar cookies, web beacons, identificadores de dispositivo, endereço IP e informações sobre suas visitas a este e a outros sites para veicular, limitar, medir e proteger anúncios. Dependendo da localização, configurações e consentimento, os anúncios podem ser personalizados ou não.</p><p>Saiba mais em <a href=\"https://policies.google.com/technologies/partner-sites\">como o Google usa informações de sites ou apps que usam nossos serviços</a>, <a href=\"https://policies.google.com/privacy\">política de privacidade do Google</a> e <a href=\"https://myadcenter.google.com/\">Minha central de anúncios</a>.</p>"),
            ("Suas escolhas", "<p>Você pode bloquear ou excluir cookies nas configurações do navegador, usar navegação privada e gerenciar publicidade personalizada nos controles do Google. Quando uma mensagem de consentimento for exibida, você poderá aceitar, recusar ou alterar as opções disponíveis. Bloquear cookies ou armazenamento local pode afetar a publicidade e impedir que o site lembre seu tema.</p>"),
            ("Compartilhamento e provedores", "<p>As informações só são compartilhadas quando necessário com provedores que hospedam, distribuem, protegem ou medem o site, com o Google e seus parceiros para o AdSense, e divulgadas quando exigido por lei ou necessário para proteger direitos, segurança ou o serviço. Não vendemos informações pessoais por dinheiro. Ainda assim, parte da atividade de cookies de publicidade pode ser tratada como “compartilhamento” para publicidade comportamental entre contextos segundo algumas leis; os controles acima permitem limitá-la.</p>"),
            ("Retenção e segurança", "<p>Registros do servidor e correspondências são mantidos apenas pelo tempo razoavelmente necessário para segurança, solução de problemas, obrigações legais e resposta, depois são excluídos ou anonimizados quando viável. Usamos medidas técnicas e organizacionais razoáveis, mas nenhum serviço de Internet pode garantir segurança absoluta.</p>"),
            ("Seus direitos", "<p>Dependendo de onde você mora, pode ter direitos de acessar, corrigir, excluir, restringir ou se opor ao processamento de suas informações pessoais e retirar o consentimento quando o processamento depender dele. Envie a solicitação para {email}. Pode ser necessário verificá-la antes de agir.</p>"),
            ("Links externos, crianças e alterações", "<p>Links para o GitHub e outros sites externos seguem as políticas desses sites. Este site de documentação não é direcionado a crianças. Podemos atualizar esta política quando o site ou seus provedores mudarem; a data acima será revisada e a versão atual permanecerá nesta página.</p>"),
        ],
        "contact_intro": "Perguntas sobre o Pmd, correções na documentação, problemas do site, privacidade ou publicidade podem ser enviados por e-mail. Não há formulário de contato, portanto envios de formulário não são coletados.",
        "contact_sections": [
            ("E-mail", "<p><a class=\"btn\" href=\"mailto:{email_plain}\">{email_plain}</a></p><p>Inclua a página ou versão envolvida, o que você esperava, o que aconteceu e etapas para reproduzir um problema técnico. Não envie senhas, chaves privadas, dados de cartão de pagamento ou documentos de identidade por e-mail.</p>"),
            ("Código-fonte e bugs", "<p>Relatos públicos de bugs e discussões de recursos devem ir para as <a href=\"https://github.com/PMD-Lang/pmd/issues\">issues do GitHub do Pmd</a>. Correções do site podem ser relatadas nas <a href=\"https://github.com/PMD-Lang/pmd-website/issues\">issues do GitHub do pmd-website</a>. Tudo publicado lá é público.</p>"),
            ("Segurança e privacidade", "<p>Para uma possível vulnerabilidade ou solicitação de privacidade, envie e-mail para {email} em vez de abrir uma issue pública. Inclua detalhes suficientes para reproduzir, sem segredos nem informações pessoais de outra pessoa.</p>"),
            ("Resposta", "<p>As mensagens são lidas conforme o tempo permite. O Pmd é um projeto de código aberto e esta página não promete prazo de resposta de suporte nem acordo de nível de serviço.</p>"),
        ],
    },
    "it": {
        "privacy_title": "Informativa sulla privacy",
        "privacy_label": "Privacy",
        "privacy_desc": "Come pmdlang.com tratta log del server, e-mail, preferenze locali, cookie e dati pubblicitari di Google AdSense.",
        "contact_title": "Contatti",
        "contact_label": "Contatti",
        "contact_desc": "Contatta Pmd Language per linguaggio, documentazione, sito, privacy, pubblicità o sicurezza.",
        "updated": "Data di efficacia: 24 dicembre 2026",
        "privacy_intro": "Questa informativa spiega quali informazioni vengono trattate quando visiti pmdlang.com, perché vengono trattate e quali scelte hai. Il sito è gestito da Pmd Language. Le domande sulla privacy possono essere inviate a {email}.",
        "privacy_sections": [
            ("Informazioni trattate", "<p>pmdlang.com non ha account utente, modulo di contatto, newsletter o pagamenti. Non ti chiediamo quindi di creare un profilo o inviare dati di pagamento su questo sito.</p><ul><li><strong>Log del server e di sicurezza.</strong>I fornitori di hosting, distribuzione dei contenuti e sicurezza possono trattare indirizzo IP, informazioni su browser e dispositivo, pagine richieste, pagina di provenienza, data e ora ed eventi di errore o sicurezza. Servono a fornire il sito, prevenire abusi, diagnosticare guasti e proteggere il servizio.</li><li><strong>E-mail inviate.</strong>Se ci contatti, trattiamo indirizzo e-mail, nome se fornito, messaggio e allegati per leggerli e rispondere.</li><li><strong>Preferenza locale.</strong>Il sito salva la scelta del tema chiaro o scuro nella memoria locale del browser con la chiave <code>pmd-theme</code>. La preferenza resta sul dispositivo, salvo sincronizzazione da browser o estensioni.</li></ul>"),
            ("Cookie e Google AdSense", "<p>Questo sito usa Google AdSense per mostrare pubblicità. Google e i suoi partner pubblicitari possono usare cookie, web beacon, identificatori del dispositivo, indirizzo IP e informazioni sulle visite a questo e ad altri siti per erogare, limitare, misurare e proteggere gli annunci. A seconda di posizione, impostazioni e consenso, gli annunci possono essere personalizzati o non personalizzati.</p><p>Per saperne di più: <a href=\"https://policies.google.com/technologies/partner-sites\">come Google usa le informazioni provenienti da siti o app che utilizzano i nostri servizi</a>, <a href=\"https://policies.google.com/privacy\">informativa sulla privacy di Google</a> e <a href=\"https://myadcenter.google.com/\">Il mio centro annunci</a>.</p>"),
            ("Le tue scelte", "<p>Puoi bloccare o eliminare i cookie nelle impostazioni del browser, usare la navigazione privata e gestire la pubblicità personalizzata tramite i controlli di Google. Quando viene mostrato un messaggio di consenso, puoi accettare, rifiutare o modificare le opzioni disponibili. Bloccare cookie o memoria locale può influire sulla pubblicità e impedire al sito di ricordare il tema.</p>"),
            ("Condivisione e fornitori", "<p>Le informazioni sono condivise solo se necessario con fornitori che ospitano, distribuiscono, proteggono o misurano il sito, con Google e i suoi partner pubblicitari per AdSense, e divulgate quando richiesto dalla legge o necessario per proteggere diritti, sicurezza o servizio. Non vendiamo dati personali in cambio di denaro. Parte dell’attività dei cookie pubblicitari può comunque essere considerata “condivisione” per pubblicità comportamentale cross-context secondo alcune leggi; i controlli sopra consentono di limitarla.</p>"),
            ("Conservazione e sicurezza", "<p>Log del server e corrispondenza sono conservati solo per il tempo ragionevolmente necessario a sicurezza, risoluzione dei problemi, obblighi legali e risposte, poi eliminati o anonimizzati quando possibile. Usiamo misure tecniche e organizzative ragionevoli, ma nessun servizio Internet può garantire sicurezza assoluta.</p>"),
            ("I tuoi diritti", "<p>A seconda del luogo di residenza, potresti avere diritti di accesso, correzione, cancellazione, limitazione o opposizione al trattamento dei dati personali e di revoca del consenso quando il trattamento si basa su di esso. Invia la richiesta a {email}. Potrebbe essere necessaria una verifica prima di agire.</p>"),
            ("Link esterni, minori e modifiche", "<p>I link a GitHub e ad altri siti esterni sono regolati dalle loro politiche. Questo sito di documentazione non è rivolto ai minori. Possiamo aggiornare l’informativa quando cambiano sito o fornitori; la data sopra sarà aggiornata e la versione corrente resterà su questa pagina.</p>"),
        ],
        "contact_intro": "Domande su Pmd, correzioni alla documentazione, problemi del sito, privacy o pubblicità possono essere inviate via e-mail. Non c’è un modulo di contatto, quindi non vengono raccolti invii da modulo.",
        "contact_sections": [
            ("E-mail", "<p><a class=\"btn\" href=\"mailto:{email_plain}\">{email_plain}</a></p><p>Indica pagina o versione interessata, risultato atteso, cosa è successo e passaggi per riprodurre un problema tecnico. Non inviare password, chiavi private, dati di carte di pagamento o documenti d’identità via e-mail.</p>"),
            ("Codice sorgente e bug", "<p>Segnalazioni pubbliche di bug e discussioni sulle funzionalità vanno nelle <a href=\"https://github.com/PMD-Lang/pmd/issues\">issue GitHub di Pmd</a>. Le correzioni del sito possono essere segnalate nelle <a href=\"https://github.com/PMD-Lang/pmd-website/issues\">issue GitHub di pmd-website</a>. Quanto pubblicato lì è pubblico.</p>"),
            ("Sicurezza e privacy", "<p>Per una possibile vulnerabilità o una richiesta privacy, scrivi a {email} invece di aprire una issue pubblica. Includi dettagli sufficienti per riprodurre il problema, senza segreti o dati personali altrui.</p>"),
            ("Risposta", "<p>I messaggi vengono letti quando il tempo lo consente. Pmd è un progetto open source e questa pagina non promette tempi di risposta del supporto né un accordo sul livello di servizio.</p>"),
        ],
    },
    "nl": {
        "privacy_title": "Privacybeleid",
        "privacy_label": "Privacy",
        "privacy_desc": "Hoe pmdlang.com serverlogboeken, e-mail, lokale voorkeuren, cookies en advertentiegegevens van Google AdSense verwerkt.",
        "contact_title": "Contact",
        "contact_label": "Contact",
        "contact_desc": "Neem contact op met Pmd Language over de taal, documentatie, website, privacy, advertenties of beveiliging.",
        "updated": "Ingangsdatum: 24 december 2026",
        "privacy_intro": "Dit beleid legt uit welke informatie wordt verwerkt wanneer je pmdlang.com bezoekt, waarom dat gebeurt en welke keuzes je hebt. De site wordt beheerd door Pmd Language. Privacyvragen kunnen naar {email} worden gestuurd.",
        "privacy_sections": [
            ("Verwerkte informatie", "<p>pmdlang.com heeft geen gebruikersaccounts, contactformulier, nieuwsbrief of betaling. We vragen je daarom niet om op deze site een profiel te maken of betaalgegevens te versturen.</p><ul><li><strong>Server- en beveiligingslogboeken.</strong>Aanbieders van hosting, contentlevering en beveiliging kunnen IP-adres, browser- en apparaatinformatie, opgevraagde pagina’s, verwijzende pagina, datum en tijd en fout- of beveiligingsgebeurtenissen verwerken. Dit dient om de site te leveren, misbruik te voorkomen, storingen te diagnosticeren en de dienst te beschermen.</li><li><strong>E-mails die je stuurt.</strong>Als je contact opneemt, verwerken we e-mailadres, opgegeven naam, bericht en bijlagen om te lezen en te antwoorden.</li><li><strong>Lokale voorkeur.</strong>De site bewaart je keuze voor een licht of donker thema in de lokale opslag van de browser onder de sleutel <code>pmd-theme</code>. Die voorkeur blijft op je apparaat, tenzij browser of extensies haar synchroniseren.</li></ul>"),
            ("Cookies en Google AdSense", "<p>Deze site gebruikt Google AdSense om advertenties te tonen. Google en zijn advertentiepartners kunnen cookies, webbeacons, apparaat-ID’s, IP-adres en informatie over bezoeken aan deze en andere sites gebruiken om advertenties te leveren, beperken, meten en beschermen. Afhankelijk van locatie, instellingen en toestemming kunnen advertenties gepersonaliseerd of niet-gepersonaliseerd zijn.</p><p>Meer informatie: <a href=\"https://policies.google.com/technologies/partner-sites\">hoe Google informatie gebruikt van sites of apps die onze diensten gebruiken</a>, <a href=\"https://policies.google.com/privacy\">privacybeleid van Google</a> en <a href=\"https://myadcenter.google.com/\">Mijn advertentiecentrum</a>.</p>"),
            ("Jouw keuzes", "<p>Je kunt cookies blokkeren of verwijderen in browserinstellingen, privé browsen gebruiken en gepersonaliseerde advertenties beheren via Google-bedieningselementen. Wanneer een toestemmingsbericht wordt getoond, kun je daar accepteren, weigeren of beschikbare keuzes wijzigen. Cookies of lokale opslag blokkeren kan advertenties beïnvloeden en voorkomen dat de site je thema onthoudt.</p>"),
            ("Delen en dienstverleners", "<p>Informatie wordt alleen gedeeld wanneer nodig met aanbieders die de site hosten, leveren, beveiligen of meten, met Google en advertentiepartners voor AdSense, en bekendgemaakt wanneer wettelijk vereist of nodig om rechten, veiligheid of de dienst te beschermen. We verkopen geen persoonsgegevens voor geld. Een deel van advertentiecookie-activiteit kan volgens sommige privacywetten toch als “delen” voor cross-context gedragsadvertenties gelden; bovenstaande bedieningselementen helpen dit te beperken.</p>"),
            ("Bewaring en beveiliging", "<p>Serverlogboeken en correspondentie worden alleen bewaard zolang redelijkerwijs nodig voor beveiliging, probleemoplossing, wettelijke plichten en antwoorden; daarna worden ze verwijderd of waar praktisch geanonimiseerd. We gebruiken redelijke technische en organisatorische maatregelen, maar geen internetdienst kan absolute veiligheid garanderen.</p>"),
            ("Jouw rechten", "<p>Afhankelijk van je woonplaats kun je rechten hebben op inzage, correctie, verwijdering, beperking of bezwaar tegen verwerking van persoonsgegevens en intrekking van toestemming wanneer verwerking daarop berust. Stuur een verzoek naar {email}. Verificatie kan nodig zijn voordat we handelen.</p>"),
            ("Externe links, kinderen en wijzigingen", "<p>Links naar GitHub en andere externe sites vallen onder hun eigen beleid. Deze documentatiesite is niet gericht op kinderen. We kunnen dit beleid bijwerken wanneer site of aanbieders veranderen; de datum hierboven wordt aangepast en de huidige versie blijft op deze pagina.</p>"),
        ],
        "contact_intro": "Vragen over Pmd, correcties in documentatie, websiteproblemen, privacy of advertenties kunnen per e-mail worden gestuurd. Er is geen contactformulier, dus formulierinzendingen worden niet verzameld.",
        "contact_sections": [
            ("E-mail", "<p><a class=\"btn\" href=\"mailto:{email_plain}\">{email_plain}</a></p><p>Vermeld de betrokken pagina of release, wat je verwachtte, wat er gebeurde en stappen om een technisch probleem te reproduceren. Stuur geen wachtwoorden, privésleutels, betaalkaartgegevens of identiteitsdocumenten per e-mail.</p>"),
            ("Broncode en bugs", "<p>Openbare bugmeldingen en functiediscussies horen in de <a href=\"https://github.com/PMD-Lang/pmd/issues\">GitHub-issues van Pmd</a>. Website-correcties kunnen in de <a href=\"https://github.com/PMD-Lang/pmd-website/issues\">GitHub-issues van pmd-website</a>. Alles wat daar wordt gepubliceerd is openbaar.</p>"),
            ("Beveiliging en privacy", "<p>Voor een vermoedelijke kwetsbaarheid of privacyverzoek mail je naar {email} in plaats van een openbaar issue te openen. Geef genoeg details om te reproduceren, zonder geheimen of persoonsgegevens van anderen.</p>"),
            ("Reactie", "<p>Berichten worden gelezen als de tijd het toelaat. Pmd is een open-sourceproject en deze pagina belooft geen responstijd voor ondersteuning of service-level agreement.</p>"),
        ],
    },
})


def page_url(lang, slug):
    prefix = "" if lang == "en" else f"/{lang}"
    return f"{prefix}/{slug}/"


def page_path(lang, slug):
    return ROOT / (slug if lang == "en" else f"{lang}/{slug}") / "index.html"


def format_body(text):
    email_link = f'<a href="mailto:{EMAIL}">{EMAIL}</a>'
    return text.format(email=email_link, email_plain=EMAIL)


def body_html(lang, slug):
    data = CONTENT[lang]
    title = data[f"{slug}_title"]
    intro = format_body(data[f"{slug}_intro"])
    sections = data[f"{slug}_sections"]
    parts = [f"<h1>{html.escape(title)}</h1>"]
    if slug == "privacy":
        parts.append(f'<p class="muted">{html.escape(data["updated"])}</p>')
    parts.append(f"<p>{intro}</p>")
    for heading, body in sections:
        parts.append(f"<h2>{html.escape(heading)}</h2>")
        parts.append(format_body(body))
    return "\n".join(parts)


def replace_meta(source, attr, key, value):
    pattern = rf'(<meta {attr}="{re.escape(key)}" content=")[^"]*(">)'
    updated, count = re.subn(pattern, lambda m: m.group(1) + html.escape(value, quote=True) + m.group(2), source, count=1)
    if count != 1:
        raise ValueError(f"meta {key} not found exactly once")
    return updated


def update_json_ld(source, lang, slug, title, desc):
    match = re.search(r'<script type="application/ld\+json">(.*?)</script>', source, re.S)
    if not match:
        raise ValueError("JSON-LD not found")
    data = json.loads(match.group(1))
    url = SITE + page_url(lang, slug)
    for node in data.get("@graph", []):
        node_type = node.get("@type")
        if node_type == "WebPage":
            node["@id"] = url + "#webpage"
            node["url"] = url
            node["name"] = title
            node["description"] = desc
            node["breadcrumb"] = {"@id": url + "#breadcrumb"}
        elif node_type == "BreadcrumbList":
            node["@id"] = url + "#breadcrumb"
            items = node.get("itemListElement", [])
            if len(items) >= 2:
                items[1]["name"] = title
                items[1]["item"] = url
        elif node_type in {"ComputerLanguage", "SoftwareApplication"}:
            # Keep the language/product description from About; only the
            # WebPage node should describe this legal/contact page.
            pass
    rendered = json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    return source[:match.start(1)] + rendered + source[match.end(1):]


def add_footer_links(source, lang):
    data = CONTENT[lang]
    privacy_url = page_url(lang, "privacy")
    contact_url = page_url(lang, "contact")
    if f'href="{privacy_url}"' in source and f'href="{contact_url}"' in source:
        return source
    about_url = page_url(lang, "about")
    pattern = rf'(<li><a href="{re.escape(about_url)}">.*?</a></li>)'
    links = (
        f'<li><a href="{privacy_url}">{html.escape(data["privacy_label"])}</a></li>'
        f'<li><a href="{contact_url}">{html.escape(data["contact_label"])}</a></li>'
    )
    updated, count = re.subn(pattern, lambda m: m.group(1) + links, source, count=1)
    if count != 1:
        raise ValueError(f"footer About link not found for {lang}")
    return updated


def generate_page(lang, slug):
    shell_path = page_path(lang, "about")
    source = shell_path.read_text(encoding="utf-8")
    data = CONTENT[lang]
    title = data[f"{slug}_title"]
    desc = data[f"{slug}_desc"]
    url = page_url(lang, slug)
    absolute = SITE + url

    source, count = re.subn(
        r"<title>.*?</title>",
        f"<title>{html.escape(title)} — Pmd (.pd)</title>",
        source,
        count=1,
        flags=re.S,
    )
    if count != 1:
        raise ValueError(f"title not found for {lang}/{slug}")
    source = replace_meta(source, "name", "description", desc)
    source, count = re.subn(
        r'<link rel="canonical" href="[^"]*">',
        f'<link rel="canonical" href="{absolute}">',
        source,
        count=1,
    )
    if count != 1:
        raise ValueError(f"canonical not found for {lang}/{slug}")

    for code in LOCALES:
        href = SITE + page_url(code, slug)
        pattern = rf'(<link rel="alternate" hreflang="{code}" href=")[^"]*(">)'
        source, count = re.subn(pattern, lambda m, href=href: m.group(1) + href + m.group(2), source, count=1)
        if count != 1:
            raise ValueError(f"hreflang {code} not found for {lang}/{slug}")
    source, count = re.subn(
        r'(<link rel="alternate" hreflang="x-default" href=")[^"]*(">)',
        lambda m: m.group(1) + SITE + page_url("en", slug) + m.group(2),
        source,
        count=1,
    )
    if count != 1:
        raise ValueError(f"x-default hreflang not found for {lang}/{slug}")

    source = replace_meta(source, "property", "og:title", f"{title} — Pmd (.pd)")
    source = replace_meta(source, "property", "og:description", desc)
    source = replace_meta(source, "property", "og:url", absolute)
    source = update_json_ld(source, lang, slug, title, desc)

    # The language switcher in the About shell points at About in every
    # locale; retarget only that menu to this slug.
    menu_match = re.search(r'<div class="langdrop-menu" role="menu">.*?</div>', source, re.S)
    if not menu_match:
        raise ValueError(f"language menu not found for {lang}/{slug}")
    menu = menu_match.group(0).replace("/about/", f"/{slug}/")
    source = source[:menu_match.start()] + menu + source[menu_match.end():]

    # Privacy/Contact are footer pages, not main-nav pages.
    nav_match = re.search(r'<nav aria-label="[^"]*">.*?</nav>', source, re.S)
    if not nav_match:
        raise ValueError(f"main nav not found for {lang}/{slug}")
    nav = nav_match.group(0).replace(' class="active"', "")
    source = source[:nav_match.start()] + nav + source[nav_match.end():]

    body = body_html(lang, slug)
    source, count = re.subn(
        r'<main id="main"><div class="wrap">.*?</div></main>',
        f'<main id="main"><div class="wrap">\n{body}\n</div></main>',
        source,
        count=1,
        flags=re.S,
    )
    if count != 1:
        raise ValueError(f"main body not replaced for {lang}/{slug}")

    source = add_footer_links(source, lang)
    output = page_path(lang, slug)
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(source, encoding="utf-8")


def update_existing_footers():
    for path in sorted(ROOT.rglob("*.html")):
        if ".git" in path.parts:
            continue
        source = path.read_text(encoding="utf-8")
        match = re.search(r'<html lang="([a-z]{2})">', source)
        if not match or match.group(1) not in CONTENT:
            raise ValueError(f"unsupported html lang in {path}")
        updated = add_footer_links(source, match.group(1))
        if updated != source:
            path.write_text(updated, encoding="utf-8")


def update_search_indexes():
    for lang in LOCALES:
        path = ROOT / "assets" / f"search-{lang}.json"
        entries = json.loads(path.read_text(encoding="utf-8"))
        urls = {page_url(lang, slug) for slug in SLUGS}
        entries = [entry for entry in entries if entry.get("u") not in urls]
        data = CONTENT[lang]
        for slug in SLUGS:
            entries.append({
                "t": data[f"{slug}_title"],
                "d": data[f"{slug}_desc"],
                "u": page_url(lang, slug),
                "k": (
                    "privacy cookies adsense google personal data"
                    if slug == "privacy"
                    else "contact email support security privacy"
                ),
            })
        path.write_text(json.dumps(entries, ensure_ascii=False) + "\n", encoding="utf-8")


def update_sitemap():
    path = ROOT / "sitemap.xml"
    lines = path.read_text(encoding="utf-8").splitlines()
    legal_urls = {
        SITE + page_url(lang, slug)
        for lang in LOCALES
        for slug in SLUGS
    }
    lines = [
        line for line in lines
        if not any(f"<loc>{url}</loc>" in line for url in legal_urls)
    ]
    output = []
    for line in lines:
        output.append(line)
        for lang in LOCALES:
            if f"<loc>{SITE + page_url(lang, 'about')}</loc>" in line:
                for slug in SLUGS:
                    output.append(
                        f"  <url><loc>{SITE + page_url(lang, slug)}</loc>"
                        f"<lastmod>{LASTMOD}</lastmod><changefreq>yearly</changefreq></url>"
                    )
    path.write_text("\n".join(output) + "\n", encoding="utf-8")


def update_build_en_footer():
    path = ROOT / "build_en.py"
    source = path.read_text(encoding="utf-8")
    if '<a href="/privacy/">Privacy</a>' not in source:
        old = '<li><a href="/about/">About Pmd</a></li>'
        new = old + '<li><a href="/privacy/">Privacy</a></li><li><a href="/contact/">Contact</a></li>'
        if source.count(old) != 1:
            raise ValueError("build_en.py footer About link not found exactly once")
        path.write_text(source.replace(old, new, 1), encoding="utf-8")


def update_llms():
    path = ROOT / "llms.txt"
    source = path.read_text(encoding="utf-8")
    if "https://pmdlang.com/privacy/" not in source:
        old = "- Contact: thuong@pmdlang.com\n"
        new = (
            "- Contact: thuong@pmdlang.com (https://pmdlang.com/contact/)\n"
            "- Privacy: https://pmdlang.com/privacy/\n"
        )
        if source.count(old) != 1:
            raise ValueError("llms.txt contact line not found exactly once")
        path.write_text(source.replace(old, new, 1), encoding="utf-8")

    path = ROOT / "llms-full.txt"
    source = path.read_text(encoding="utf-8")
    if "https://pmdlang.com/privacy/" not in source:
        old = "> Contact: thuong@pmdlang.com · License: MIT OR Apache-2.0\n"
        new = (
            "> Contact: thuong@pmdlang.com (https://pmdlang.com/contact/) · "
            "Privacy: https://pmdlang.com/privacy/ · License: MIT OR Apache-2.0\n"
        )
        if source.count(old) != 1:
            raise ValueError("llms-full.txt contact line not found exactly once")
        path.write_text(source.replace(old, new, 1), encoding="utf-8")


def main():
    missing = [lang for lang in LOCALES if lang not in CONTENT]
    if missing:
        raise SystemExit(f"Missing locales: {', '.join(missing)}")
    for lang in LOCALES:
        for slug in SLUGS:
            generate_page(lang, slug)
    update_existing_footers()
    update_search_indexes()
    update_sitemap()
    update_build_en_footer()
    update_llms()
    print(f"Generated {len(LOCALES) * len(SLUGS)} Privacy/Contact pages")


if __name__ == "__main__":
    main()
