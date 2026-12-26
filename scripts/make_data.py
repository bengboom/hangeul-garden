from pathlib import Path
import json

ROOT=Path(__file__).resolve().parents[1]
consonants=[
('ㄱ','g / k','기역','舌根轻触软腭。和 ㅋ、ㄲ 对照听。'),('ㄴ','n','니은','舌尖抵住上齿龈，气流走鼻腔。'),('ㄷ','d / t','디귿','舌尖抵住齿龈。不要直接当作汉语 d。'),('ㄹ','r / l','리을','元音之间常是轻弹舌，收音时接近 l。'),('ㅁ','m','미음','双唇闭合，气流走鼻腔。'),('ㅂ','b / p','비읍','双唇闭合后放开，和 ㅍ、ㅃ 对照听。'),('ㅅ','s','시옷','在 ㅣ 等元音前，听起来接近较软的 sh。'),('ㅇ','∅ / ng','이응','在声母位置不发音，在收音位置读 ng。'),('ㅈ','j','지읒','和 ㅊ、ㅉ 成组比较。'),('ㅊ','ch','치읓','送气音，口前可以感到气流。'),('ㅋ','k','키읔','送气音。比较 가 / 카 / 까。'),('ㅌ','t','티읕','送气音。比较 다 / 타 / 따。'),('ㅍ','p','피읖','送气音。比较 바 / 파 / 빠。'),('ㅎ','h','히읗','轻轻呼气；进入词语后常受邻音影响。'),
('ㄲ','kk','쌍기역','紧音：起音更紧，送气较弱。'),('ㄸ','tt','쌍디귿','紧音；不是把同一个音读两遍。'),('ㅃ','pp','쌍비읍','紧音：双唇释放时更紧。'),('ㅆ','ss','쌍시옷','紧音，和 ㅅ 对照听。'),('ㅉ','jj','쌍지읒','紧音，和 ㅈ、ㅊ 对照听。')]
vowels=[('ㅏ','a','아','张口，舌位较低。'),('ㅑ','ya','야','在 a 前带一个短促的 y。'),('ㅓ','eo','어','单个元音，不是 e 加 o；嘴唇不明显收圆。'),('ㅕ','yeo','여','在 eo 前带短促的 y。'),('ㅗ','o','오','圆唇，注意与 ㅓ 对照。'),('ㅛ','yo','요','在 o 前带短促的 y。'),('ㅜ','u','우','圆唇向前，和 ㅡ 对照。'),('ㅠ','yu','유','在 u 前带短促的 y。'),('ㅡ','eu','으','单个元音；嘴唇不收圆，不要读成英语 you。'),('ㅣ','i','이','嘴角稍向两侧，舌位较高。'),('ㅐ','ae','애','与 ㅔ 在许多现代说话人的语音中很接近。'),('ㅒ','yae','얘','带 y 的 ㅐ。'),('ㅔ','e','에','和 ㅐ 的拼写仍要分别记。'),('ㅖ','ye','예','带 y 的 ㅔ。'),('ㅘ','wa','와','ㅗ ＋ ㅏ。'),('ㅙ','wae','왜','ㅗ ＋ ㅐ。'),('ㅚ','oe','외','现代常听起来接近 we；罗马字仍写 oe。'),('ㅝ','wo','워','ㅜ ＋ ㅓ。'),('ㅞ','we','웨','ㅜ ＋ ㅔ。'),('ㅟ','wi','위','ㅜ ＋ ㅣ。'),('ㅢ','ui','의','ㅡ ＋ ㅣ；实际读音随词中位置、用法而变。')]
letters=[]
for i,(k,r,name,note) in enumerate(consonants):
 letters.append(dict(id='c'+str(i),k=k,r=r,name=name,note=note,group='基础辅音' if i<14 else '紧音',tts=chr(0xAC00+'ㄱㄲㄴㄷㄸㄹㅁㅂㅃㅅㅆㅇㅈㅉㅊㅋㅌㅍㅎ'.index(k)*588),soundLabel='加 ㅏ 听音'))
for i,(k,r,tts,note) in enumerate(vowels):
 letters.append(dict(id='v'+str(i),k=k,r=r,name=tts,note=note,group='基础元音' if i<10 else '扩展元音',tts=tts,soundLabel='加 ㅇ 听音'))
raw='''你好|안녕하세요|annyeonghaseyo|日常|안녕하세요. 만나서 반가워요.|你好，很高兴见到你。
谢谢|감사합니다|gamsahamnida|日常|정말 감사합니다.|真的非常感谢。
是 / 好的|네|ne|日常|네, 좋아요.|好的，可以。
不是 / 不用|아니요|aniyo|日常|아니요, 괜찮아요.|不用了，没关系。
水|물|mul|日常|물 주세요.|请给我水。
咖啡|커피|keopi|日常|커피 한 잔 주세요.|请给我一杯咖啡。
今天|오늘|oneul|日常|오늘 시간이 있어요.|今天有时间。
明天|내일|naeil|日常|내일 만나요.|明天见。
朋友|친구|chingu|日常|친구와 같이 가요.|和朋友一起去。
名字|이름|ireum|日常|이름이 뭐예요?|你叫什么名字？
韩文|한글|hangeul|语言|한글을 배워요.|我在学韩文。
韩语|한국어|hangugeo|语言|한국어를 공부해요.|我在学韩语。
中文|중국어|junggugeo|语言|중국어를 할 수 있어요.|我会说中文。
发音|발음|bareum|语言|발음이 어려워요.|发音很难。
字幕|자막|jamak|语言|자막이 있어요?|有字幕吗？
意思|뜻|tteut|语言|무슨 뜻이에요?|是什么意思？
音乐剧|뮤지컬|myujikeol|音乐剧|뮤지컬을 좋아해요.|我喜欢音乐剧。
演员|배우|baeu|音乐剧|좋아하는 배우예요.|这是我喜欢的演员。
演出|공연|gongyeon|音乐剧|오늘 공연이 있어요.|今天有演出。
舞台|무대|mudae|音乐剧|무대가 멋있어요.|舞台很棒。
歌|노래|norae|音乐剧|이 노래가 좋아요.|我喜欢这首歌。
票|표|pyo|音乐剧|표가 있어요?|还有票吗？
座位|좌석|jwaseok|音乐剧|제 좌석은 어디예요?|我的座位在哪里？
观众|관객|gwangaek|音乐剧|관객이 많아요.|观众很多。
感动|감동|gamdong|音乐剧|정말 감동적이에요.|真的很感人。
曹承佑|조승우|Jo Seung-u|音乐剧|조승우 배우를 좋아해요.|我喜欢曹承佑演员。
海德薇|헤드윅|Hedeuwik|音乐剧|헤드윅을 보고 싶어요.|我想看《海德薇》。
入口|입구|ipgu|出行|입구가 어디예요?|入口在哪里？
出口|출구|chulgu|出行|출구는 저쪽이에요.|出口在那边。
地铁|지하철|jihacheol|出行|지하철로 가요.|坐地铁去。
车站|역|yeok|出行|역이 가까워요.|车站很近。
洗手间|화장실|hwajangsil|出行|화장실이 어디예요?|洗手间在哪里？
这里|여기|yeogi|出行|여기 앉아도 돼요?|可以坐这里吗？
那里|저기|jeogi|出行|저기 보세요.|请看那里。
多少 / 多少钱|얼마|eolma|出行|얼마예요?|多少钱？
时间|시간|sigan|出行|시간이 얼마나 걸려요?|需要多长时间？'''
words=[]
for i,line in enumerate(raw.splitlines()):
 zh,k,r,cat,ex,exzh=line.split('|');words.append(dict(id='w'+str(i),k=k,r=r,zh=zh,cat=cat,ex=ex,exzh=exzh,tts=k))
rawp='''안녕하세요.|annyeonghaseyo|你好。|日常交流|안녕：安宁；하세요：礼貌表达。先把整句作为招呼记住。
만나서 반가워요.|mannaseo bangawoyo|很高兴见到你。|日常交流|만나서：因为见到；반가워요：很高兴。
천천히 말해 주세요.|cheoncheonhi malhae juseyo|请说慢一点。|日常交流|천천히：慢慢地；말해 주세요：请说。
다시 말해 주세요.|dasi malhae juseyo|请再说一遍。|日常交流|다시：再一次；-아/어 주세요：请帮我做……。
잘 모르겠어요.|jal moreugesseoyo|我不太明白。|日常交流|잘：好好地；모르겠어요：不明白、不确定。
한국어를 배우고 있어요.|hangugeoreul baeugo isseoyo|我正在学韩语。|日常交流|한국어를：韩语（宾语）；배우고 있어요：正在学。
이게 무슨 뜻이에요?|ige museun tteusieyo|这个是什么意思？|日常交流|이게：这个（이것이 的缩略）；무슨 뜻：什么意思。
사진을 찍어도 돼요?|sajineul jjigeodo dwaeyo|可以拍照吗？|日常交流|사진：照片；-아/어도 돼요?：可以……吗？
뮤지컬을 좋아해요.|myujikeoreul joahaeyo|我喜欢音乐剧。|看音乐剧|뮤지컬을：音乐剧（宾语）；좋아해요：喜欢。
조승우 배우를 좋아해요.|Jo Seung-u baeureul joahaeyo|我喜欢曹承佑演员。|看音乐剧|조승우：曹承佑；배우：演员；-를 좋아해요：喜欢……。
헤드윅을 보고 싶어요.|Hedeuwigeul bogo sipeoyo|我想看《海德薇》。|看音乐剧|헤드윅：海德薇；보고 싶어요：想看。
오늘 공연은 몇 시에 시작해요?|oneul gongyeoneun myeot sie sijakhaeyo|今天的演出几点开始？|看音乐剧|오늘：今天；공연은：演出（主题）；몇 시에：在几点；시작해요：开始。
자막이 있어요?|jamagi isseoyo|有字幕吗？|看音乐剧|자막이：字幕（主语）；있어요?：有吗？
제 좌석은 어디예요?|je jwaseogeun eodiyeyo|我的座位在哪里？|看音乐剧|제：我的（谦称）；좌석은：座位（主题）；어디예요?：在哪里？
노래가 정말 좋아요.|noraega jeongmal joayo|歌真的很好听。|表达感受|노래가：歌（主语）；정말：真的；좋아요：很好。
정말 감동적이었어요.|jeongmal gamdongjeogieosseoyo|真的很感人。|表达感受|감동적：令人感动的；-이었어요：过去时的礼貌表达。
다시 보고 싶어요.|dasi bogo sipeoyo|我想再看一次。|表达感受|다시：再一次；보고 싶어요：想看。
이 장면이 기억에 남아요.|i jangmyeoni gieoge namayo|这个场景让我印象深刻。|表达感受|이 장면：这个场景；기억에 남아요：留在记忆里。
화장실이 어디예요?|hwajangsiri eodiyeyo|洗手间在哪里？|出行点餐|화장실이：洗手间（主语）；어디예요?：在哪里？
이거 하나 주세요.|igeo hana juseyo|请给我一个这个。|出行点餐|이거：这个；하나：一个；주세요：请给我。
카드로 결제할 수 있어요?|kadeuro gyeoljehal su isseoyo|可以刷卡付款吗？|出行点餐|카드로：用卡；결제하다：付款；-ㄹ 수 있어요?：能……吗？
여기 앉아도 돼요?|yeogi anjado dwaeyo|我可以坐这里吗？|出行点餐|여기：这里；앉다：坐；-아도 돼요?：可以……吗？
얼마예요?|eolmayeyo|多少钱？|出行点餐|얼마：多少、多少钱；-예요：礼貌句尾。
감사합니다. 좋은 하루 보내세요.|gamsahamnida. joeun haru bonaeseyo|谢谢，祝你今天愉快。|日常交流|좋은 하루：美好的一天；보내세요：请度过……。'''
phrases=[]
for i,line in enumerate(rawp.splitlines()):
 k,r,zh,cat,note=line.split('|');phrases.append(dict(id='p'+str(i),k=k,r=r,zh=zh,cat=cat,note=note,tts=k))
# Interest expansion: original teaching examples, not quotations from either work.
# Retain Hedwig as a foreign-name transliteration example (w26).
phrases = [x for x in phrases if x['id'] != 'p10']
extra_words = [
('사상검증구역: 더 커뮤니티','sasang geomjeung guyeok: deo keomyuniti','思想验证区域：The Community','作品名','이 프로그램을 좋아해요.','我喜欢这个节目。','community','사상：思想；검증：验证；구역：区域。这是一档社会实验生存综艺。'),
('선의의 경쟁','seonuiui gyeongjaeng','善意的竞争','作品名','이 드라마를 좋아해요.','我喜欢这部剧。','rivalry','선의：善意；의：的；경쟁：竞争。标题里的 의 是属格助词，常可读作 에。'),
('성별','seongbyeol','性别','性别与认同','성별로 판단하지 마세요.','请不要根据性别作判断。','community','常见于分类、登记与日常讨论；具体含义随语境变化，不总能直接等同于生理性别。'),
('젠더','jendeo','社会性别 / gender','性别与认同','젠더에 대해 이야기해요.','我们来谈谈社会性别。','community','借自英语 gender，常用于社会角色、规范及相关议题。与 성별 在实际用法中有交叠。'),
('성 정체성','seong jeongcheseong','性别认同','性别与认同','성 정체성을 존중해요.','尊重性别认同。','community','指一个人对自身性别的认识；与性倾向是不同概念。'),
('논바이너리','nonbaineori','非二元性别 / non-binary','性别与认同','저는 논바이너리예요.','我是非二元性别者。','community','一种自我认同表达，不根据外表替别人确定身份。'),
('트랜스젠더','teuraenseujendeo','跨性别 / transgender','性别与认同','트랜스젠더의 권리도 중요해요.','跨性别者的权利也很重要。','community','非二元与跨性别概念可以交叠，个体是否采用该称呼由本人决定。'),
('성적 지향','seongjeok jihyang','性倾向','性别与认同','성적 지향은 사람마다 달라요.','每个人的性倾向有所不同。','community','与性别认同、性别表达分开理解。'),
('무성애','museongae','无性恋','性别与认同','무성애에 대해 더 알고 싶어요.','我想进一步了解无性恋。','community','讨论性吸引的取向或谱系，不等于没有感情，也不自动说明浪漫倾向。'),
('퀴어','kwieo','酷儿 / queer','性别与认同','퀴어 이야기에 관심이 있어요.','我对酷儿故事感兴趣。','community,rivalry','可作身份或文化用语；尊重当事人的自我称呼，不把它自动套到角色身上。'),
('성소수자','seongsosuja','性与性别少数群体','性别与认同','성소수자의 권리를 존중해요.','尊重性与性别少数群体的权利。','community','韩国讨论 LGBT+ 议题时常用的概括词。'),
('페미니즘','peminijeum','女性主义 / feminism','性别与认同','페미니즘에 관심이 있어요.','我对女性主义感兴趣。','community','也可说 여성주의；这是议题词汇，不代表节目中每位参与者的立场。'),
('평등','pyeongdeung','平等','性别与认同','모두의 평등이 중요해요.','所有人的平等都很重要。','community','与公平 공정 的侧重点不同；不把它作为女性主义的反义词。'),
('차별','chabyeol','歧视 / 差别对待','性别与认同','차별에 반대해요.','我反对歧视。','community,rivalry','성차별：性别歧视；차별하다：歧视。'),
('편견','pyeongyeon','偏见','性别与认同','편견 없이 듣고 싶어요.','我想不带偏见地听一听。','community,rivalry','편견 없이：不带偏见；常与 판단하다（判断）搭配。'),
('존중','jonjung','尊重','性别与认同','서로를 존중해요.','彼此尊重。','community,rivalry','존중하다：尊重；서로：彼此。'),
('계급','gyegeup','阶级','阶级与立场','계급에 대해 토론해요.','我们讨论阶级。','community','常用于阶级关系或等级体系；不与 계층 在所有场合互换。'),
('계층','gyecheung','阶层','阶级与立场','계층 간 격차가 커요.','阶层间的差距很大。','community,rivalry','常说 사회 계층（社会阶层）、소득 계층（收入阶层）。'),
('보수','bosu','保守 / 保守派','阶级与立场','보수와 진보가 토론해요.','保守派与进步派进行讨论。','community','보수적：保守的；政治、文化和生活方式上的保守并不必然一致。'),
('진보','jinbo','进步 / 进步派','阶级与立场','진보적인 생각도 들어 봐요.','也听听进步取向的想法。','community','진보적：进步的；具体政治位置依国家与议题而异。'),
('좌파','jwapa','左派','阶级与立场','좌파와 우파의 차이가 뭐예요?','左派和右派有什么区别？','community','不把 좌파 / 우파 与 진보 / 보수 当成在所有语境中完全同义。'),
('우파','upa','右派','阶级与立场','우파의 주장도 들어 봐요.','也听听右派的主张。','community','주장：主张；政治标签本身不能说明一个人的全部看法。'),
('가치관','gachigwan','价值观','阶级与立场','가치관이 서로 달라요.','彼此的价值观不同。','community','가치：价值；-관：观念、看法。'),
('신념','sinnyeom','信念','阶级与立场','자신의 신념을 설명해요.','解释自己的信念。','community','신：信；념：念（汉字词）。先听整词，与 가치관 对照记忆。'),
('개방성','gaebangseong','开放性','阶级与立场','개방성도 중요한 주제예요.','开放性也是一个重要议题。','community','개방적：开放的；词义依讨论对象而定。'),
('전통','jeontong','传统','阶级与立场','전통에 대해 어떻게 생각해요?','你怎么看待传统？','community','전통적：传统的；与保守相关，但不是完全同义词。'),
('불평등','bulpyeongdeung','不平等','阶级与立场','불평등을 줄이고 싶어요.','我想减少不平等。','community,rivalry','불-：不；평등：平等。'),
('특권','teukgwon','特权','阶级与立场','특권에 대해 생각해 봐요.','思考一下特权。','community,rivalry','可用于制度性优势或特殊权利的讨论。'),
('재분배','jaebunbae','再分配','阶级与立场','재분배가 필요할까요?','需要再分配吗？','community','재-：再；분배：分配。'),
('복지','bokji','福利 / 社会保障','阶级与立场','복지를 늘려야 할까요?','应该增加社会福利吗？','community','사회 복지：社会福利；教学问题不预设唯一政治答案。'),
('공동체','gongdongche','共同体 / 社群','共同体与讨论','공동체의 규칙을 정해요.','制定共同体的规则。','community','공동：共同；규칙：规则。'),
('토론','toron','讨论 / 辩论','共同体与讨论','함께 토론해요.','一起讨论吧。','community','토론하다：讨论、辩论；토론 프로그램：讨论节目。'),
('투표','tupyo','投票','共同体与讨论','투표로 대표를 뽑아요.','通过投票选出代表。','community','투표하다：投票；대표：代表。'),
('권력','gwollyeok','权力','共同体与讨论','권력은 누구에게 있어요?','权力掌握在谁手里？','community,rivalry','권력 读音有流音化，听起来接近 궐력。'),
('연대','yeondae','团结 / 声援','共同体与讨论','서로 연대할 수 있어요.','彼此可以团结起来。','community,rivalry','社会议题中常指 solidarity；其他语境还可表示年代。'),
('합의','habui','共识 / 达成一致','共同体与讨论','합의가 필요해요.','需要达成一致。','community','합의하다：达成一致；不等于每个人原先就持相同观点。'),
('선의','seonui','善意','校园与关系','그 말은 선의였을까요?','那句话是出于善意吗？','rivalry','与 의（的）组合就得到标题里的 선의의。'),
('경쟁','gyeongjaeng','竞争','校园与关系','경쟁이 너무 치열해요.','竞争太激烈了。','rivalry,community','경쟁하다：竞争；경쟁자：竞争者。'),
('입시','ipsi','升学考试 / 招生考试','校园与关系','입시 때문에 스트레스를 받아요.','因为升学考试而感到压力。','rivalry','입학시험 的缩略；常说 입시 경쟁（升学竞争）。'),
('성적','seongjeok','成绩','校园与关系','성적이 전부는 아니에요.','成绩并不是一切。','rivalry','此处作名词是成绩；성적 지향 里的 성적 是“性的”，要看搭配。'),
('전학생','jeonhaksaeng','转学生','校园与关系','새 전학생이 왔어요.','来了一个新转学生。','rivalry','전학：转学；학생：学生。'),
('우정','ujeong','友情','校园与关系','우정이 중요해요.','友情很重要。','rivalry','不把所有亲密关系都直接判定为友情或爱情。'),
('신뢰','silloe','信任','校园与关系','신뢰를 쌓고 싶어요.','我想建立信任。','rivalry,community','신뢰 读音接近 실뢰；쌓다：积累。'),
('질투','jiltu','嫉妒','校园与关系','질투하는 마음도 이해해요.','也能理解嫉妒的心情。','rivalry','질투하다：嫉妒；描述情绪不等于替角色下定论。'),
('욕망','yongmang','欲望 / 渴望','校园与关系','인물마다 욕망이 달라요.','每个人物的渴望不同。','rivalry','욕망 读音有鼻音化；不只表示性欲，也可指成功、地位等渴望。'),
('비밀','bimil','秘密','校园与关系','비밀을 알고 싶어요.','我想知道秘密。','rivalry','비밀을 지키다：保守秘密。'),
('공정','gongjeong','公平 / 公正','校园与关系','이 경쟁은 공정한가요?','这场竞争公平吗？','rivalry,community','공정하다：公平、公正；可与 평등、불평등 对照。'),
('관계','gwangye','关系','校园与关系','두 사람의 관계가 궁금해요.','我很好奇两个人的关系。','rivalry','관계 可指人际关系或事物之间的关联，不预设恋爱关系。'),
('유제이','Yu Je-i','柳在伊（角色）','作品名','유제이는 어떤 인물이에요?','柳在伊是怎样的人物？','rivalry','《善意的竞争》角色。中文译名可能因字幕版本而异，以韩文名辨认。'),
('우슬기','U Seul-gi','禹瑟琪（角色）','作品名','우슬기는 전학생이에요.','禹瑟琪是转学生。','rivalry','《善意的竞争》角色。中文译名可能因字幕版本而异，以韩文名辨认。'),
]
for i,(k,r,zh,cat,ex,exzh,themes,note) in enumerate(extra_words,36):
 words.append(dict(id='w'+str(i),k=k,r=r,zh=zh,cat=cat,ex=ex,exzh=exzh,tts=k,themes=themes.split(','),note=note))
extra_phrases = [
('저는 논바이너리예요.','jeoneun nonbaineoriyeyo','我是非二元性别者。','性别与认同','저는：我（主题）；논바이너리：非二元性别；-예요：礼貌句尾。自我介绍句型，可按自己的认同选用。','community'),
('성별과 성적 지향은 달라요.','seongbyeolgwa seongjeok jihyangeun dallayo','性别和性倾向是不同的。','性别与认同','성별：性别；-과：和；성적 지향：性倾向；달라요：不同。','community'),
('성 정체성을 존중해 주세요.','seong jeongcheseongeul jonjunghae juseyo','请尊重性别认同。','性别与认同','성 정체성을：性别认同（宾语）；존중해 주세요：请尊重。','community'),
('저는 페미니즘에 관심이 있어요.','jeoneun peminijeume gwansimi isseoyo','我对女性主义感兴趣。','性别与认同','-에 관심이 있어요：对……感兴趣。也可把主题换成 다른 주제（其他议题）。','community'),
('보수와 진보는 어떻게 달라요?','bosuwa jinboneun eotteoke dallayo','保守和进步有什么不同？','思想验证区域','보수：保守；진보：进步；어떻게 달라요?：怎样不同？概念需结合具体议题理解。','community'),
('계급에 대해 어떻게 생각해요?','gyegeube daehae eotteoke saenggakhaeyo','你怎么看待阶级？','思想验证区域','계급：阶级；-에 대해：关于；어떻게 생각해요?：你怎么看？','community'),
('생각이 달라도 함께 살 수 있어요.','saenggagi dallado hamkke sal su isseoyo','即使想法不同，也可以共同生活。','思想验证区域','생각：想法；달라도：即使不同；함께：一起；-ㄹ 수 있어요：可以……。','community'),
('누구에게 투표할 거예요?','nuguege tupyohal geoyeyo','你准备投票给谁？','思想验证区域','누구에게：给谁；투표하다：投票；-ㄹ 거예요：将要、打算。','community'),
('상금을 어떻게 나눌까요?','sanggeumeul eotteoke nanulkkayo','奖金怎么分配呢？','思想验证区域','상금：奖金；나누다：分配、分享；-ㄹ까요?：征求意见。','community'),
('그 의견에는 동의하지 않아요.','geu uigyeoneneun donguihaji anayo','我不同意那个观点。','思想验证区域','그 의견에는：对于那个观点；동의하다：同意；-지 않아요：不……。','community'),
('왜 그렇게 생각해요?','wae geureoke saenggakhaeyo','你为什么那样想？','思想验证区域','왜：为什么；그렇게：那样；생각해요：想、认为。语气会影响听起来是好奇还是质问。','community'),
('서로의 의견을 들어 봐요.','seoroui uigyeoneul deureo bwayo','听听彼此的意见吧。','思想验证区域','서로의：彼此的；의견：意见；들어 봐요：试着听一听。','community'),
('선의의 경쟁이 가능할까요?','seonuiui gyeongjaengi ganeunghalkkayo','善意的竞争可能存在吗？','善意的竞争','선의의：善意的；경쟁：竞争；가능할까요?：可能吗？借标题练习提问，不是原台词。','rivalry'),
('성적이 사람의 가치를 정하나요?','seongjeogi saramui gachireul jeonghanayo','成绩能决定一个人的价值吗？','善意的竞争','성적：成绩；사람의 가치：人的价值；정하나요?：决定吗？','rivalry'),
('출발선이 모두 같지는 않아요.','chulbalseoni modu gatjineun anayo','并不是所有人的起跑线都相同。','善意的竞争','출발선：起跑线；모두：全部；같지는 않아요：并不都一样。也可用于讨论阶层差距。','rivalry,community'),
('우정과 경쟁 사이에서 고민해요.','ujeonggwa gyeongjaeng saieseo gominhaeyo','在友情与竞争之间纠结。','善意的竞争','우정：友情；경쟁：竞争；사이에서：在……之间；고민해요：烦恼、思量。','rivalry'),
('두 사람의 관계가 궁금해요.','du saramui gwangyega gunggeumhaeyo','我很好奇两个人的关系。','善意的竞争','두 사람：两个人；관계：关系；궁금해요：好奇。可用来谈人物关系，不预设关系类型。','rivalry'),
('저 사람을 믿어도 될까요?','jeo sarameul mideodo doelkkayo','可以相信那个人吗？','善意的竞争','저 사람을：那个人（宾语）；믿다：相信；-어도 될까요?：可以……吗？','rivalry'),
('이 장면은 어떻게 해석해요?','i jangmyeoneun eotteoke haeseokhaeyo','这个场景该怎么解读？','善意的竞争','이 장면：这个场景；어떻게：如何；해석하다：解读。适用于看剧后的交流。','rivalry'),
('이건 우정일까요, 사랑일까요?','igeon ujeongilkkayo, sarangilkkayo','这是友情，还是爱情呢？','善意的竞争','이건：这个（主题）；우정：友情；사랑：爱；-일까요?：会是……吗？这是开放讨论句，不是对人物身份的判定。','rivalry'),
]
for i,(k,r,zh,cat,note,themes) in enumerate(extra_phrases,24):
 phrases.append(dict(id='p'+str(i),k=k,r=r,zh=zh,cat=cat,note=note,tts=k,themes=themes.split(',')))

from word_origins import build_origins, LINKS
origins=build_origins()
for item in words:
 item['origin']=origins[item['k']]
 item['connections']=[dict(k=k,label=label) for k,label in LINKS.get(item['k'],[])]
data=dict(letters=letters,words=words,phrases=phrases)
(ROOT/'dist/course.json').write_text(json.dumps(data,ensure_ascii=False,indent=2))
jobs={}
for item in letters+words+phrases:
 jobs[item['id']]=item['tts']
for x in words:jobs[x['id']+'ex']=x['ex']
for x in letters:
 if x['id'].startswith('c'):jobs[x['id']+'name']=x['name']
# Syllable builder: all initial consonants with the 10 basic vowels, plus lesson examples.
for l in range(19):
 for v in [0,2,4,6,8,12,13,17,18,20]:
  k=chr(0xAC00+l*588+v*28);jobs['s'+str(ord(k))]=k
for k in '한글승국강간갈감갑가나다라마바사아자차카타파하':jobs['s'+str(ord(k))]=k
(ROOT/'scripts/audio-jobs.json').write_text(json.dumps(jobs,ensure_ascii=False))
print(len(letters),'letters,',len(words),'words,',len(phrases),'phrases,',len(jobs),'audio clips')
