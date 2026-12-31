# 1688 Scraper API

Scrape 1688 with a JSON API. This repo has working Python examples for DataGuru's 1688 scraper APIs: 1688 Product Details and 1688 Product Search.

[DataGuru](https://dataguru.cc) runs the scraping, proxies, retries and parsing, and returns clean JSON. You pay only for successful requests, from $0.0006 per request, out of a prepaid balance: no subscription. New accounts get $1.00 of free credit.

## 1688 APIs

| API | What it returns | Price | Page |
| --- | --- | --- | --- |
| [1688 Product Details](#1688-product-details) | Get maximum detailed wholesale product data from a 1688.com offer URL including tiered wholesale price ladders, MOQ, full specifications, SKU variation matrix, supplier profile, and high-res media gallery. | $0.0006 | [https://dataguru.cc/apis/1688-product-details/](https://dataguru.cc/apis/1688-product-details/) |
| [1688 Product Search](#1688-product-search) | Search 1688.com wholesale offers by keyword and get products with wholesale prices, transaction volumes, repeat purchase rates, seller locations, and trust badges. | $0.0006 | [https://dataguru.cc/apis/1688-product-search/](https://dataguru.cc/apis/1688-product-search/) |

## Quick start

1. Create a free account and an API key at [dashboard.dataguru.cc](https://dashboard.dataguru.cc).
2. Install and run:

```bash
git clone https://github.com/dataguru-cc/1688-scraper-api.git
cd 1688-scraper-api
pip install -r requirements.txt
export DATAGURU_API_KEY="your key"
python examples/sdk_example.py 1688-product-details
```

## Examples

Every example covers all 2 1688 APIs. Pass an API name to run just one; with no name each script runs them all, and each call is billed at the price above.

| File | Style | Run |
| --- | --- | --- |
| [`examples/sdk_example.py`](examples/sdk_example.py) | [DataGuru Python SDK](https://github.com/dataguru-cc/dataguru-python) (`pip install dataguru-sdk`), one function per API, saves JSON to `output/` | `python examples/sdk_example.py` |
| [`examples/requests_example.py`](examples/requests_example.py) | Plain `requests`, synchronous | `python examples/requests_example.py` |
| [`examples/async_example.py`](examples/async_example.py) | `asyncio` + `httpx`, concurrent with a limit | `python examples/async_example.py` |
| [`examples/scrapy_spider.py`](examples/scrapy_spider.py) | Scrapy spider, items to JSON/CSV | `scrapy runspider examples/scrapy_spider.py -O 1688.json` |

All requests use the header `Authorization: Api-Key YOUR_API_KEY`. Errors return `{"success": false, "error": {"code", "message", "request_id"}}`, with HTTP 402 when the balance runs out and 429 (with `Retry-After`) when rate limited. Failed requests are not charged.

## API reference

### 1688 Product Details

Get maximum detailed wholesale product data from a 1688.com offer URL including tiered wholesale price ladders, MOQ, full specifications, SKU variation matrix, supplier profile, and high-res media gallery.

- Endpoint: `POST https://api.dataguru.cc/api/v1/1688/products/details`
- Price: $0.0006 per successful request ($0.60 per 1,000)
- Rate limit: 100 requests/minute
- Page and live playground: https://dataguru.cc/apis/1688-product-details/
- Documentation: https://dataguru.cc/documentation/1688-product-details/

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `location` | string | no | Two-letter country code for proxy routing (default CN). |
| `product_url` | string | yes | Full 1688 offer URL (e.g. https://detail.1688.com/offer/896192389922.html). |

**Response fields:** `offer_id`, `title`, `url`, `category`, `pricing`, `trade_info`, `seller`, `specifications`, `specifications_detailed`, `sku_props`, `skus`, `images`, `video`, `services`, `package_info`, `detail_url`, `error`, plus `_metadata`

```bash
curl -X POST "https://api.dataguru.cc/api/v1/1688/products/details" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"product_url": "https://detail.1688.com/offer/940552377308.html"}'
```

<details><summary>Response schema</summary>

Values are type placeholders from the API's published schema, not real data.

```json
{
  "offer_id": "841571573444",
  "title": "高级感ins条纹iphone16手机壳苹果17复古棕支架15pro max适用18软",
  "url": "https://detail.1688.com/offer/841571573444.html",
  "category": {
    "id": 1042207,
    "name": "手机保护套"
  },
  "pricing": {
    "display_price": "5.20-5.80",
    "min_price": 5.2,
    "max_price": 5.8,
    "currency": "CNY",
    "unit": "件",
    "price_ladder": [
      {
        "begin_amount": 1,
        "price": 5.8
      },
      {
        "begin_amount": 100,
        "price": 5.5
      },
      {
        "begin_amount": 1000,
        "price": 5.2
      }
    ]
  },
  "trade_info": {
    "min_order_quantity": 1,
    "total_inventory": 426830,
    "total_sold": 5892
  },
  "seller": {
    "company_name": "广东塔下科技有限责任公司",
    "login_id": "广州塔下数码科技",
    "user_id": 2887242526,
    "member_id": "b2b-288724252696949",
    "shop_url": "https://hztyjf.1688.com",
    "service_score": "4.0分",
    "repeat_purchase_rate": "76.88%"
  },
  "specifications": {
    "适用机型": "iPhone",
    "材质": "tpu",
    "工艺": "彩绘",
    "款式": "软壳",
    "品牌": "塔下",
    "功能": "防摔",
    "流行元素": "支架",
    "货号": "【糯米】117",
    "颜色": "烟灰蓝 竖条纹满屏+咖啡豆支架,豆粉色 粉棕竖条纹+酒啡豆支架,奶油黄 棕黑小点+烘咖圆支架,奶酪白 棕浪几何+檀棕圆支架,烟灰蓝 奶白签黑点+酸奶油圆支架",
    "适用型号": "18promax,18pro,18,17promax,17pro,17,16promax,16pro,16plus,16,15promax,15pro,15,14promax,14pro,14,13promax,13pro,13,12pro max(6.7),12/12pro,11",
    "支持订制": "支持",
    "风格": "日韩,艺术,个性,原创,几何,文艺,小众,ins风",
    "是否IP授权": "否",
    "颜色分类": "蓝色"
  },
  "specifications_detailed": [
    {
      "fid": 3216,
      "name": "颜色",
      "value": "烟灰蓝 竖条纹满屏+咖啡豆支架,豆粉色 粉棕竖条纹+酒啡豆支架,奶油黄 棕黑小点+烘咖圆支架,奶酪白 棕浪几何+檀棕圆支架,烟灰蓝 奶白签黑点+酸奶油圆支架",
      "values": [
        "烟灰蓝 竖条纹满屏+咖啡豆支架",
        "豆粉色 粉棕竖条纹+酒啡豆支架",
        "奶油黄 棕黑小点+烘咖圆支架",
        "奶酪白 棕浪几何+檀棕圆支架",
        "烟灰蓝 奶白签黑点+酸奶油圆支架"
      ]
    },
    {
      "fid": 100018377,
      "name": "适用型号",
      "value": "18promax,18pro,18,17promax,17pro,17,16promax,16pro,16plus,16,15promax,15pro,15,14promax,14pro,14,13promax,13pro,13,12pro max(6.7),12/12pro,11",
      "values": [
        "18promax",
        "18pro",
        "18",
        "17promax",
        "17pro"
      ]
    },
    {
      "fid": 401,
      "name": "风格",
      "value": "日韩,艺术,个性,原创,几何,文艺,小众,ins风",
      "values": [
        "日韩",
        "艺术",
        "个性",
        "原创",
        "几何"
      ]
    }
  ],
  "sku_props": [
    {
      "property_name": "颜色",
      "options": [
        {
          "name": "烟灰蓝 竖条纹满屏+咖啡豆支架",
          "image_url": "https://cbu01.alicdn.com/img/ibank/O1CN01tm6OXy1UWxSWTqPKQ_!!2887242526-0-cib.jpg"
        },
        {
          "name": "豆粉色 粉棕竖条纹+酒啡豆支架",
          "image_url": "https://cbu01.alicdn.com/img/ibank/O1CN0184kkCT1UWxVkyPMVp_!!2887242526-0-cib.jpg"
        }
      ]
    },
    {
      "property_name": "适用型号",
      "options": [
        {
          "name": "18promax",
          "image_url": null
        },
        {
          "name": "18pro",
          "image_url": null
        }
      ]
    }
  ],
  "skus": [
    {
      "sku_id": "6300020934297",
      "spec_id": "ae809412564513e3afc39f3a7dbe30e6",
      "name": "奶酪白 棕浪几何+檀棕圆支架 > 18pro",
      "price": 5.8,
      "stock": 3995,
      "sale_count": 0
    },
    {
      "sku_id": "6079856422142",
      "spec_id": "5620929f2ef96602ed6942ff8b91adcb",
      "name": "烟灰蓝 奶白签黑点+酸奶油圆支架 > 15promax",
      "price": 5.8,
      "stock": 3971,
      "sale_count": 0
    },
    {
      "sku_id": "6079856422177",
      "spec_id": "54177fb0f188628e93bc843bf5b4426e",
      "name": "奶油黄 棕黑小点+烘咖圆支架 > 11",
      "price": 5.8,
      "stock": 3983,
      "sale_count": 0
    }
  ],
  "images": [
    "https://cbu01.alicdn.com/img/ibank/O1CN01tm6OXy1UWxSWTqPKQ_!!2887242526-0-cib.jpg",
    "https://cbu01.alicdn.com/img/ibank/O1CN010DXlUg1UWxSX6YcB3_!!2887242526-0-cib.jpg",
    "https://cbu01.alicdn.com/img/ibank/O1CN01JOcbtC1UWxSYS0PQl_!!2887242526-0-cib.jpg",
    "https://cbu01.alicdn.com/img/ibank/O1CN01TT6T9E1UWxSWTqTUc_!!2887242526-0-cib.jpg",
    "https://cbu01.alicdn.com/img/ibank/O1CN016Pudf51UWxSXV5kcW_!!2887242526-0-cib.jpg"
  ],
  "video": {
    "coverUrl": "https://cbu01.alicdn.com/img/ibank/O1CN01FRNVr11Bs2zv18z4b_!!0-0-cib.jpg",
    "videoId": 485490473402,
    "state": 6,
    "title": "糯米 蓝条纹+棕支架",
    "videoUrl": "https://cloud.video.taobao.com/play/u/2887242526/p/2/e/6/t/1/485490473402.mp4"
  },
  "services": [
    {
      "name": "7天无理由退货",
      "description": "满足相应条件下，卖家需支持7天无理由，其中定制订单不支持“7天无理由退货”。",
      "link": null
    },
    {
      "name": "晚发必赔",
      "description": "若商家未按订单约定的时间发货，您可以在订单详情申请赔付",
      "link": "https://air.1688.com/app/ctf-page/protection-air/claim-rule.html"
    }
  ],
  "package_info": {
    "unit_weight": 0.04,
    "weights_per_sku": [
      {
        "volume": 0.0,
        "length": 0.0,
        "width": 0.0,
        "weight": 40,
        "height": 0.0
      }
    ]
  },
  "detail_url": "https://itemcdn.tmall.com/1688offer/icoss3128684688dc08aa6bcd06968d",
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "1688 Product Details",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

</details>

### 1688 Product Search

Search 1688.com wholesale offers by keyword and get products with wholesale prices, transaction volumes, repeat purchase rates, seller locations, and trust badges.

- Endpoint: `POST https://api.dataguru.cc/api/v1/1688/products/search`
- Price: $0.0006 per request ($0.60 per 1,000)
- Rate limit: 100 requests/minute
- Page and live playground: https://dataguru.cc/apis/1688-product-search/
- Documentation: https://dataguru.cc/documentation/1688-product-search/

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `limit` | integer | no | Number of search results to return (1-100). One search page holds about 20; larger limits read the following pages. Default: `20`. |
| `location` | string | no | Two-letter country code for proxy routing (default CN). |
| `page` | integer | no | Page number for pagination. Default: `1`. |
| `query` | string | yes | Search keywords, e.g. "手机壳" or "t shirt" |

**Response fields:** `query`, `total_results`, `total_found`, `returned_results`, `returned_count`, `filter_tags`, `products`, `error`, plus `_metadata`

```bash
curl -X POST "https://api.dataguru.cc/api/v1/1688/products/search" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "手机壳"}'
```

<details><summary>Response schema</summary>

Values are type placeholders from the API's published schema, not real data.

```json
{
  "query": "手机壳",
  "total_results": 19,
  "total_found": 19,
  "returned_results": 19,
  "returned_count": 19,
  "filter_tags": [
    "产品",
    "找工厂",
    "综合",
    "销量",
    "价格"
  ],
  "products": [
    {
      "offer_id": "927875250705",
      "title": "跨境适用于苹果18promax手机壳磁吸16e防摔磨砂 iphone17pm保护套 跨境适用于苹果18promax手机壳磁吸16e防摔磨砂 iphone17pm保护套",
      "price": 6.65,
      "currency": "CNY",
      "sales_volume": "成交3000+笔",
      "repeat_purchase_rate": "复购率: 37%",
      "location": "佛山市",
      "tags": [
        "深度验厂"
      ],
      "image": "https://cbu01.alicdn.com/img/ibank/O1CN01zrqVrk1nbye1GPiPy_!!2850655109-0-cib.jpg_270x270xzq60.jpg",
      "url": "https://detail.1688.com/offer/927875250705.html",
      "mobile_url": "https://m.1688.com/offer/927875250705.html"
    },
    {
      "offer_id": "951582449859",
      "title": "苹果17新款创意iPhone炫彩轻奢磁吸手机壳可切换背板全包三合一 苹果17新款创意iPhone炫彩轻奢磁吸 手机 壳 可切换背板全包三合一",
      "price": 24.7,
      "currency": "CNY",
      "sales_volume": "成交28笔",
      "repeat_purchase_rate": "复购率: 11%",
      "location": "广州市",
      "tags": [
        "深度验厂",
        "深度验商"
      ],
      "image": "https://cbu01.alicdn.com/img/ibank/O1CN01YEM3lk1g8w9NL6zBR_!!2207574064098-0-cib.jpg_270x270xzq60.jpg",
      "url": "https://detail.1688.com/offer/951582449859.html",
      "mobile_url": "https://m.1688.com/offer/951582449859.html"
    },
    {
      "offer_id": "672929783458",
      "title": "适用苹果18promax透明手机壳iphone17tpu防摔16太空全包13保护套 适用苹果18promax透明 手机壳 iphone17tpu防摔16太空全包13保护套",
      "price": 0.76,
      "currency": "CNY",
      "sales_volume": "成交12万+笔",
      "repeat_purchase_rate": "复购率: 12%",
      "location": "广州市",
      "tags": [
        "8年",
        "深度验厂"
      ],
      "image": "https://cbu01.alicdn.com/img/ibank/O1CN01UxXIwH1nJC0Vepo8t_!!2206457435068-0-cib.jpg_270x270xzq60.jpg",
      "url": "https://detail.1688.com/offer/672929783458.html",
      "mobile_url": "https://m.1688.com/offer/672929783458.html"
    }
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "1688 Product Search",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

</details>

## More

- Python SDK and examples for all DataGuru APIs: [github.com/dataguru-cc/dataguru-python](https://github.com/dataguru-cc/dataguru-python) ([docs](https://dataguru-python.readthedocs.io/))
- Every API, with a live playground: [https://dataguru.cc/apis/](https://dataguru.cc/apis/)
- Use DataGuru from Claude, ChatGPT or Cursor through the MCP server: [https://dataguru.cc/mcp/](https://dataguru.cc/mcp/)
- Run thousands of inputs from a CSV at half price with batch jobs: [https://dataguru.cc/documentation/](https://dataguru.cc/documentation/)
- Other scraper APIs: [Airbnb](https://github.com/dataguru-cc/airbnb-scraper-api), [Alibaba](https://github.com/dataguru-cc/alibaba-scraper-api), [AliExpress](https://github.com/dataguru-cc/aliexpress-scraper-api), [Amazon](https://github.com/dataguru-cc/amazon-scraper-api), [Apple App Store](https://github.com/dataguru-cc/apple-app-store-scraper-api), [arXiv](https://github.com/dataguru-cc/arxiv-scraper-api), [ASOS](https://github.com/dataguru-cc/asos-scraper-api), [Best Buy](https://github.com/dataguru-cc/best-buy-scraper-api), [Booking.com](https://github.com/dataguru-cc/booking-scraper-api), [Brave Search](https://github.com/dataguru-cc/brave-search-scraper-api), [CA State Bar](https://github.com/dataguru-cc/california-state-bar-scraper-api), [Capterra](https://github.com/dataguru-cc/capterra-scraper-api), [CoinGecko](https://github.com/dataguru-cc/coingecko-scraper-api), [CoinMarketCap](https://github.com/dataguru-cc/coinmarketcap-scraper-api), [Companies House](https://github.com/dataguru-cc/companies-house-scraper-api), [Costco](https://github.com/dataguru-cc/costco-scraper-api), [CourtListener](https://github.com/dataguru-cc/courtlistener-scraper-api), [Crunchbase](https://github.com/dataguru-cc/crunchbase-scraper-api), [Direct Macro](https://github.com/dataguru-cc/direct-macro-scraper-api), [Discord](https://github.com/dataguru-cc/discord-scraper-api), [DoorDash](https://github.com/dataguru-cc/doordash-scraper-api), [eBay](https://github.com/dataguru-cc/ebay-scraper-api), [Etsy](https://github.com/dataguru-cc/etsy-scraper-api), [Expedia](https://github.com/dataguru-cc/expedia-scraper-api), [Fiverr](https://github.com/dataguru-cc/fiverr-scraper-api), [FL Attorneys](https://github.com/dataguru-cc/florida-attorneys-scraper-api), [Flipkart](https://github.com/dataguru-cc/flipkart-scraper-api), [GitHub](https://github.com/dataguru-cc/github-scraper-api), [Glassdoor](https://github.com/dataguru-cc/glassdoor-scraper-api), [Google Flights](https://github.com/dataguru-cc/google-flights-scraper-api), [Google Patents](https://github.com/dataguru-cc/google-patents-scraper-api), [Google Play](https://github.com/dataguru-cc/google-play-scraper-api), [Google Scholar](https://github.com/dataguru-cc/google-scholar-scraper-api), [Google Search](https://github.com/dataguru-cc/google-search-scraper-api), [Grubhub](https://github.com/dataguru-cc/grubhub-scraper-api), [Home Depot](https://github.com/dataguru-cc/home-depot-scraper-api), [Hotels.com](https://github.com/dataguru-cc/hotels-com-scraper-api), [Instagram](https://github.com/dataguru-cc/instagram-scraper-api), [Investing.com](https://github.com/dataguru-cc/investing-com-scraper-api), [Justia](https://github.com/dataguru-cc/justia-scraper-api), [Kayak](https://github.com/dataguru-cc/kayak-scraper-api), [Kick](https://github.com/dataguru-cc/kick-scraper-api), [Lazada](https://github.com/dataguru-cc/lazada-scraper-api), [LinkedIn](https://github.com/dataguru-cc/linkedin-scraper-api), [MarketWatch](https://github.com/dataguru-cc/marketwatch-scraper-api), [Mercado Libre](https://github.com/dataguru-cc/mercado-libre-scraper-api), [Monster](https://github.com/dataguru-cc/monster-scraper-api), [NY Attorneys](https://github.com/dataguru-cc/new-york-attorneys-scraper-api), [OpenCorporates](https://github.com/dataguru-cc/opencorporates-scraper-api), [OpenTable](https://github.com/dataguru-cc/opentable-scraper-api), [PACER](https://github.com/dataguru-cc/pacer-scraper-api), [Pennsylvania Attorneys](https://github.com/dataguru-cc/pennsylvania-attorneys-scraper-api), [PitchBook](https://github.com/dataguru-cc/pitchbook-scraper-api), [Product Hunt](https://github.com/dataguru-cc/product-hunt-scraper-api), [PubMed](https://github.com/dataguru-cc/pubmed-scraper-api), [Reddit](https://github.com/dataguru-cc/reddit-scraper-api), [Redfin](https://github.com/dataguru-cc/redfin-scraper-api), [Resy](https://github.com/dataguru-cc/resy-scraper-api), [Rightmove](https://github.com/dataguru-cc/rightmove-scraper-api), [SEC EDGAR](https://github.com/dataguru-cc/sec-edgar-scraper-api), [Seeking Alpha](https://github.com/dataguru-cc/seeking-alpha-scraper-api), [SHEIN](https://github.com/dataguru-cc/shein-scraper-api), [Shopee](https://github.com/dataguru-cc/shopee-scraper-api), [Skyscanner](https://github.com/dataguru-cc/skyscanner-scraper-api), [Stack Overflow](https://github.com/dataguru-cc/stack-overflow-scraper-api), [State Bar of Texas](https://github.com/dataguru-cc/state-bar-of-texas-scraper-api), [Taobao](https://github.com/dataguru-cc/taobao-scraper-api), [Target](https://github.com/dataguru-cc/target-scraper-api), [TikTok](https://github.com/dataguru-cc/tiktok-scraper-api), [TradingView](https://github.com/dataguru-cc/tradingview-scraper-api), [TripAdvisor](https://github.com/dataguru-cc/tripadvisor-scraper-api), [Trulia](https://github.com/dataguru-cc/trulia-scraper-api), [TrustRadius](https://github.com/dataguru-cc/trustradius-scraper-api), [Twitch](https://github.com/dataguru-cc/twitch-scraper-api), [Uber Eats](https://github.com/dataguru-cc/uber-eats-scraper-api), [Upwork](https://github.com/dataguru-cc/upwork-scraper-api), [USPTO](https://github.com/dataguru-cc/uspto-scraper-api), [Vrbo](https://github.com/dataguru-cc/vrbo-scraper-api), [Walmart](https://github.com/dataguru-cc/walmart-scraper-api), [Wayfair](https://github.com/dataguru-cc/wayfair-scraper-api), [WIPO](https://github.com/dataguru-cc/wipo-scraper-api), [X (Twitter)](https://github.com/dataguru-cc/twitter-scraper-api), [Yahoo Finance](https://github.com/dataguru-cc/yahoo-finance-scraper-api), [Yelp](https://github.com/dataguru-cc/yelp-scraper-api), [YouTube](https://github.com/dataguru-cc/youtube-scraper-api), [Zillow](https://github.com/dataguru-cc/zillow-scraper-api), [ZoomInfo](https://github.com/dataguru-cc/zoominfo-scraper-api), [Zoopla](https://github.com/dataguru-cc/zoopla-scraper-api)

## License

The example code is MIT licensed. Use of the DataGuru API is subject to the [terms of service](https://dataguru.cc/terms/).
