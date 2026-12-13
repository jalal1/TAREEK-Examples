# Third-party software and data

The results in this repository are available under CC BY 4.0 (see [LICENSE](LICENSE)).
Some files, or parts of files, come from other sources. CC BY 4.0 does not apply to
these parts. Each part keeps its own license.

## Results that use OpenStreetMap data

The road networks in the TAREEK runs come from OpenStreetMap. The results in this
repository (for example `report.html`, the figures in `evaluation/`, `counts.xml`,
`matched_devices.csv` and the pages in `graphs/`) use these networks.

Map data © OpenStreetMap contributors, available under the
[Open Database License (ODbL)](https://opendatacommons.org/licenses/odbl/).
See https://www.openstreetmap.org/copyright.

If you publish results from this repository, give the same credit.

## Data used in the examples

The examples use these datasets. The TAREEK repository contains them, or TAREEK
downloads them when it runs.

| Data | Examples | Source | License |
|---|---|---|---|
| County boundaries and population | All | U.S. Census Bureau, cartographic boundary files 2022 and American Community Survey | U.S. Government work, public domain |
| Traffic counts | All | Federal Highway Administration (FHWA), Travel Monitoring Analysis System | U.S. Government work, public domain |
| National Household Travel Survey | All | FHWA, NHTS 2022 public-use files | U.S. Government work, public domain |
| Homes, jobs and home-work flows | All | U.S. Census Bureau, LEHD Origin-Destination Employment Statistics (LODES 8, 2023) | U.S. Government work, public domain |
| Age groups and commute modes | All | U.S. Census Bureau, American Community Survey 2019-2023 5-year estimates | U.S. Government work, public domain |
| Traffic and trucks entering the region | All | FHWA, Highway Performance Monitoring System (HPMS) 2025 | U.S. Government work, public domain |
| Trips that cross the region's boundary | All | FHWA, NextGen NHTS origin-destination data 2022 | U.S. Government work, public domain |
| Custom count stations and volumes | Twin Cities examples | Minnesota Department of Transportation (MnDOT) traffic counts, Twin Cities | Public government data. No license is stated. |
| Transit lines and schedules | All | GTFS feeds of the transit agencies, found through the Mobility Database | The terms of each agency. See [Transit schedules](#transit-schedules-gtfs-feeds). |

## Transit schedules (GTFS feeds)

The transit lines and schedules of each run come from the public GTFS feeds of the
transit agencies of the region. TAREEK finds these feeds in the catalog of the
[Mobility Database](https://mobilitydatabase.org/) and downloads them when it runs. The
transit files on Hugging Face (`output_transitSchedule.xml.gz` and
`output_transitVehicles.xml.gz`) and the transit parts of the reports are built from them.
CC BY 4.0 does not apply to these parts: each feed keeps the terms of its agency.

The tables below list, for each region of TAREEK-Bench version 1.0, the feeds that its run
loaded. The feed link opens the page of the feed in the Mobility Database, which names the
agency and the source of the feed. The terms link is the license that the catalog lists for
the feed. Where the catalog lists none, see the website of the agency. We thank these
agencies for publishing their data.

### Madison, WI (`madison-20261209`, 1 feed)

| Agency | Feed | Terms |
|---|---|---|
| Metro Transit - City of Madison | [mdb-394](https://mobilitydatabase.org/feeds/gtfs/mdb-394) | Not listed |

### Birmingham, AL (`birmingham-20261209`, 2 feeds)

| Agency | Feed | Terms |
|---|---|---|
| Birmingham Jefferson County Transit Authority (MAX) | [mdb-3434](https://mobilitydatabase.org/feeds/gtfs/mdb-3434) | Not listed |
| Capital Trailways | [mdb-1308](https://mobilitydatabase.org/feeds/gtfs/mdb-1308) | Not listed |

### Portland, OR (`portland-20261209`, 43 feeds)

| Agency | Feed | Terms |
|---|---|---|
| Blue Star Bus | [mdb-256](https://mobilitydatabase.org/feeds/gtfs/mdb-256) | Not listed |
| C-TRAN (Clark County Public Transportation Benefit Area) | [mdb-258](https://mobilitydatabase.org/feeds/gtfs/mdb-258) | [license](https://c-tran.com/about-c-tran/business/c-tran-gtfs-data) |
| Canby Area Transit (CAT) | [mdb-252](https://mobilitydatabase.org/feeds/gtfs/mdb-252) | Not listed |
| Canby Ferry | [mdb-605](https://mobilitydatabase.org/feeds/gtfs/mdb-605) | Not listed |
| Caravan Airport Transportation | [mdb-127](https://mobilitydatabase.org/feeds/gtfs/mdb-127) | Not listed |
| Cascade POINT | [mdb-639](https://mobilitydatabase.org/feeds/gtfs/mdb-639) | Not listed |
| Cascades East Transit | [tld-170](https://mobilitydatabase.org/feeds/gtfs/tld-170) | Not listed |
| Central Oregon Breeze | [mdb-139](https://mobilitydatabase.org/feeds/gtfs/mdb-139) | Not listed |
| Cherriots | [mdb-128](https://mobilitydatabase.org/feeds/gtfs/mdb-128) | [license](https://www.cherriots.org/datalicense/) |
| City 2 City Shuttle | [mdb-129](https://mobilitydatabase.org/feeds/gtfs/mdb-129) | Not listed |
| Clackamas Community College (CCC) Xpress | [mdb-257](https://mobilitydatabase.org/feeds/gtfs/mdb-257) | Not listed |
| ClackCo Connects (Clackamas County) | [mdb-312](https://mobilitydatabase.org/feeds/gtfs/mdb-312) | Not listed |
| ClackCo Connects (Clackamas County) (Flex) | [mdb-2741](https://mobilitydatabase.org/feeds/gtfs/mdb-2741) | Not listed |
| ClackCo Connects (Clackamas County) (Static feed for realtime) | [mdb-2740](https://mobilitydatabase.org/feeds/gtfs/mdb-2740) | Not listed |
| Columbia Area Transit (CAT) | [mdb-260](https://mobilitydatabase.org/feeds/gtfs/mdb-260) | Not listed |
| Columbia County Rider | [mdb-3037](https://mobilitydatabase.org/feeds/gtfs/mdb-3037) | Not listed |
| Columbia County Rider | [tld-4210](https://mobilitydatabase.org/feeds/gtfs/tld-4210) | Not listed |
| Eugene to BEND | [mdb-140](https://mobilitydatabase.org/feeds/gtfs/mdb-140) | Not listed |
| Lincoln County Transit (LCT) | [mdb-23](https://mobilitydatabase.org/feeds/gtfs/mdb-23) | Not listed |
| Lower Columbia CAP (Community Action Program) | [mdb-568](https://mobilitydatabase.org/feeds/gtfs/mdb-568) | Not listed |
| Mount Adams Transportation Service | [mdb-580](https://mobilitydatabase.org/feeds/gtfs/mdb-580) | Not listed |
| NorthWest POINT | [mdb-638](https://mobilitydatabase.org/feeds/gtfs/mdb-638) | Not listed |
| Oregon Department of Transportation | [mdb-800](https://mobilitydatabase.org/feeds/gtfs/mdb-800) | [license](https://oregon-gtfs.trilliumtransit.com) |
| Oregon Express Shuttle | [mdb-132](https://mobilitydatabase.org/feeds/gtfs/mdb-132) | Not listed |
| Pacific Crest Bus Lines | [mdb-133](https://mobilitydatabase.org/feeds/gtfs/mdb-133) | Not listed |
| Ride Connection | [mdb-253](https://mobilitydatabase.org/feeds/gtfs/mdb-253) | Not listed |
| RiverCities Transit (RCT) | [mdb-259](https://mobilitydatabase.org/feeds/gtfs/mdb-259) | Not listed |
| Sandy Area Metro (SAM) | [mdb-261](https://mobilitydatabase.org/feeds/gtfs/mdb-261) | Not listed |
| Sandy Area Metro (SAM) (Static feed for realtime) | [mdb-2739](https://mobilitydatabase.org/feeds/gtfs/mdb-2739) | Not listed |
| Shuttle Oregon | [mdb-1284](https://mobilitydatabase.org/feeds/gtfs/mdb-1284) | Not listed |
| Skamania County Transit | [mdb-262](https://mobilitydatabase.org/feeds/gtfs/mdb-262) | Not listed |
| South Clackamas Transportation District | [mdb-883](https://mobilitydatabase.org/feeds/gtfs/mdb-883) | Not listed |
| South Metro Area Regional Transit (SMART) | [mdb-2706](https://mobilitydatabase.org/feeds/gtfs/mdb-2706) | Not listed |
| Sunset Empire Transportation District | [tld-4211](https://mobilitydatabase.org/feeds/gtfs/tld-4211) | Not listed |
| Sunset Empire Transportation District (SETD), Tillamook County Transportation District, Columbia County Rider | [mdb-246](https://mobilitydatabase.org/feeds/gtfs/mdb-246) | Not listed |
| Swan Island Evening Shuttle | [mdb-255](https://mobilitydatabase.org/feeds/gtfs/mdb-255) | Not listed |
| TriMet, Portland Streetcar | [mdb-247](https://mobilitydatabase.org/feeds/gtfs/mdb-247) | Not listed |
| Valley Retriever Busline | [mdb-633](https://mobilitydatabase.org/feeds/gtfs/mdb-633) | Not listed |
| Washington Park Shuttle | [mdb-254](https://mobilitydatabase.org/feeds/gtfs/mdb-254) | Not listed |
| Water Avenue Shuttle | [mdb-831](https://mobilitydatabase.org/feeds/gtfs/mdb-831) | Not listed |
| Wheatland Ferry | [mdb-833](https://mobilitydatabase.org/feeds/gtfs/mdb-833) | Not listed |
| Woodburn Transit Service (WTS) | [mdb-251](https://mobilitydatabase.org/feeds/gtfs/mdb-251) | Not listed |
| Yamhill County Transit Area | [mdb-250](https://mobilitydatabase.org/feeds/gtfs/mdb-250) | Not listed |

### Denver, CO (`denver-20261209`, 22 feeds)

| Agency | Feed | Terms |
|---|---|---|
| Adams County (Flex) | [mdb-2156](https://mobilitydatabase.org/feeds/gtfs/mdb-2156) | Not listed |
| Blue Sky Limo LLC | [mdb-2616](https://mobilitydatabase.org/feeds/gtfs/mdb-2616) | [license](https://creativecommons.org/licenses/by/4.0/) |
| Boulder County | [mdb-2191](https://mobilitydatabase.org/feeds/gtfs/mdb-2191) | Not listed |
| Bustang Outrider | [mdb-2330](https://mobilitydatabase.org/feeds/gtfs/mdb-2330) | Not listed |
| Clear Creek County Transit | [mdb-313](https://mobilitydatabase.org/feeds/gtfs/mdb-313) | Not listed |
| Colorado Mountain Express | [mdb-172](https://mobilitydatabase.org/feeds/gtfs/mdb-172) | Not listed |
| Colorado School Of Mines | [mdb-2413](https://mobilitydatabase.org/feeds/gtfs/mdb-2413) | Not listed |
| Continuum (Flex) | [mdb-2165](https://mobilitydatabase.org/feeds/gtfs/mdb-2165) | Not listed |
| Easy Ride Transportation | [mdb-1195](https://mobilitydatabase.org/feeds/gtfs/mdb-1195) | Not listed |
| Groome Transportation (Greenride) | [mdb-614](https://mobilitydatabase.org/feeds/gtfs/mdb-614) | Not listed |
| Groome Transportation - Colorado Springs Shuttle | [mdb-168](https://mobilitydatabase.org/feeds/gtfs/mdb-168) | Not listed |
| Home James | [mdb-607](https://mobilitydatabase.org/feeds/gtfs/mdb-607) | Not listed |
| Kimball County Transit Service | [mdb-2316](https://mobilitydatabase.org/feeds/gtfs/mdb-2316) | Not listed |
| Kiowa County Transit (Flex) | [mdb-2169](https://mobilitydatabase.org/feeds/gtfs/mdb-2169) | Not listed |
| Lakewood Rides (Flex) | [mdb-2171](https://mobilitydatabase.org/feeds/gtfs/mdb-2171) | Not listed |
| Omnibus (Flex) | [mdb-2175](https://mobilitydatabase.org/feeds/gtfs/mdb-2175) | Not listed |
| Regional Transportation District (Flex v2 included) | [mdb-2054](https://mobilitydatabase.org/feeds/gtfs/mdb-2054) | Not listed |
| Regional Transportation District (RTD) | [mdb-178](https://mobilitydatabase.org/feeds/gtfs/mdb-178) | [license](https://www.rtd-denver.com/business-center/open-spatial-data/gtfs-license-agreement) |
| Regional Transportation District (RTD) (Bustang) | [mdb-2280](https://mobilitydatabase.org/feeds/gtfs/mdb-2280) | Not listed |
| Transfort – City of Fort Collins (Transfort) | [mdb-3521](https://mobilitydatabase.org/feeds/gtfs/mdb-3521) | [license](http://www.ridetransfort.com/img/site_specific/uploads/Transfort_GTFS_License_Agreement.pdf) |
| University of Colorado Boulder | [mdb-181](https://mobilitydatabase.org/feeds/gtfs/mdb-181) | Not listed |
| Via Mobility | [mdb-2395](https://mobilitydatabase.org/feeds/gtfs/mdb-2395) | Not listed |

### Atlanta, GA (`atlanta-20261209`, 11 feeds)

| Agency | Feed | Terms |
|---|---|---|
| Atlanta Streetcar | [mdb-356](https://mobilitydatabase.org/feeds/gtfs/mdb-356) | [license](http://atlantaregional.com/File%20Library/Transportation/Transit/Developers-Agreement-for-Web.pdf) |
| Atlantic Regional Commission (Atlantic Station Shuttle (FREE RIDE)) | [mdb-357](https://mobilitydatabase.org/feeds/gtfs/mdb-357) | Not listed |
| Buc Shuttle | [mdb-371](https://mobilitydatabase.org/feeds/gtfs/mdb-371) | Not listed |
| CobbLinc | [mdb-3193](https://mobilitydatabase.org/feeds/gtfs/mdb-3193) | Not listed |
| Connect Douglas | [tld-5551](https://mobilitydatabase.org/feeds/gtfs/tld-5551) | Not listed |
| Emory University Cliff Shuttles | [mdb-370](https://mobilitydatabase.org/feeds/gtfs/mdb-370) | Not listed |
| Georgia Tech Stinger Bus | [tld-478_1](https://mobilitydatabase.org/feeds/gtfs/tld-478_1) | Not listed |
| Georgia Tech Trolley & Stinger Shuttles | [mdb-355](https://mobilitydatabase.org/feeds/gtfs/mdb-355) | Not listed |
| Gwinnett County Transit | [mdb-2241](https://mobilitydatabase.org/feeds/gtfs/mdb-2241) | Not listed |
| Metropolitan Atlanta Rapid Transit Authority (MARTA) | [mdb-368](https://mobilitydatabase.org/feeds/gtfs/mdb-368) | Not listed |
| Xpress | [mdb-2426](https://mobilitydatabase.org/feeds/gtfs/mdb-2426) | Not listed |

### Twin Cities, MN-WI (`twincities-20261209`, 6 feeds)

| Agency | Feed | Terms |
|---|---|---|
| Hiawathaland Transit | [mdb-2859](https://mobilitydatabase.org/feeds/gtfs/mdb-2859) | Not listed |
| Metro Transit | [mdb-205](https://mobilitydatabase.org/feeds/gtfs/mdb-205) | Not listed |
| Metro Transit (Metro Micro Service Schedule (Flex)) | [mdb-3529](https://mobilitydatabase.org/feeds/gtfs/mdb-3529) | Not listed |
| Minnesota Valley Transit Authority (MVTA) | [mdb-206](https://mobilitydatabase.org/feeds/gtfs/mdb-206) | Not listed |
| Rochester City Lines | [mdb-1279](https://mobilitydatabase.org/feeds/gtfs/mdb-1279) | Not listed |
| St. Cloud Metropolitan Transit Commission | [ntd-50028](https://mobilitydatabase.org/feeds/gtfs/ntd-50028) | Not listed |

### Seattle, WA (`seattle-20261209`, 34 feeds)

| Agency | Feed | Terms |
|---|---|---|
| Central Puget Sound Regional Transit Authority | [ntd-40-2](https://mobilitydatabase.org/feeds/gtfs/ntd-40-2) | Not listed |
| Central Puget Sound Regional Transit Authority | [ntd-40-1](https://mobilitydatabase.org/feeds/gtfs/ntd-40-1) | Not listed |
| Central Puget Sound Regional Transit Authority, Central Puget Sound Regional Transit Authority | [ntd-40-4](https://mobilitydatabase.org/feeds/gtfs/ntd-40-4) | Not listed |
| Central Puget Sound Regional Transit Authority, Central Puget Sound Regional Transit Authority | [ntd-40-3](https://mobilitydatabase.org/feeds/gtfs/ntd-40-3) | Not listed |
| City of Seattle | [ntd-23](https://mobilitydatabase.org/feeds/gtfs/ntd-23) | Not listed |
| Clallam Transit System | [mdb-3532](https://mobilitydatabase.org/feeds/gtfs/mdb-3532) | Not listed |
| Community Transit (CT) | [mdb-287](https://mobilitydatabase.org/feeds/gtfs/mdb-287) | Not listed |
| Everett Transit | [mdb-3038](https://mobilitydatabase.org/feeds/gtfs/mdb-3038) | Not listed |
| Homage: DʼArling Direct | [mdb-2311](https://mobilitydatabase.org/feeds/gtfs/mdb-2311) | Not listed |
| Intercity Transit | [mdb-266](https://mobilitydatabase.org/feeds/gtfs/mdb-266) | Not listed |
| Island Transit | [mdb-280](https://mobilitydatabase.org/feeds/gtfs/mdb-280) | Not listed |
| Jefferson Transit Authority | [mdb-838](https://mobilitydatabase.org/feeds/gtfs/mdb-838) | Not listed |
| King County Metro | [mdb-1330](https://mobilitydatabase.org/feeds/gtfs/mdb-1330) | Not listed |
| Kitsap Transit | [mdb-1304](https://mobilitydatabase.org/feeds/gtfs/mdb-1304) | [license](http://www.kitsaptransit.com/privacy-policy#developer) |
| Mason Transit Authority | [mdb-264](https://mobilitydatabase.org/feeds/gtfs/mdb-264) | Not listed |
| Microsoft Shuttles | [mdb-269](https://mobilitydatabase.org/feeds/gtfs/mdb-269) | Not listed |
| Muckleshoot Tribal Transit | [mdb-2326](https://mobilitydatabase.org/feeds/gtfs/mdb-2326) | Not listed |
| Nisqually Transit | [mdb-2327](https://mobilitydatabase.org/feeds/gtfs/mdb-2327) | Not listed |
| Pierce County Ferries | [tld-2289](https://mobilitydatabase.org/feeds/gtfs/tld-2289) | Not listed |
| Pierce Transit | [mdb-265](https://mobilitydatabase.org/feeds/gtfs/mdb-265) | Not listed |
| ruralTRANSIT | [mdb-822](https://mobilitydatabase.org/feeds/gtfs/mdb-822) | Not listed |
| Seattle Center Monorail | [tld-2290](https://mobilitydatabase.org/feeds/gtfs/tld-2290) | Not listed |
| Seattle Children's Hospital Shuttle | [mdb-270](https://mobilitydatabase.org/feeds/gtfs/mdb-270) | Not listed |
| Skagit Transit | [tld-5895](https://mobilitydatabase.org/feeds/gtfs/tld-5895) | Not listed |
| Snoqualmie Valley Transportation | [mdb-816](https://mobilitydatabase.org/feeds/gtfs/mdb-816) | Not listed |
| Snow Goose Transit | [tld-5754](https://mobilitydatabase.org/feeds/gtfs/tld-5754) | Not listed |
| Solid Ground | [tld-5755](https://mobilitydatabase.org/feeds/gtfs/tld-5755) | Not listed |
| Sound Transit | [mdb-268](https://mobilitydatabase.org/feeds/gtfs/mdb-268) | Not listed |
| Sound Transit, Metro Transit, City of Seattle - King County Metro | [mdb-267](https://mobilitydatabase.org/feeds/gtfs/mdb-267) | Not listed |
| Tulalip Transit | [tld-5760](https://mobilitydatabase.org/feeds/gtfs/tld-5760) | Not listed |
| Twin Transit | [tld-5579](https://mobilitydatabase.org/feeds/gtfs/tld-5579) | Not listed |
| Washington State Department of Transportation (WSDOT Apple Line) | [mdb-245](https://mobilitydatabase.org/feeds/gtfs/mdb-245) | Not listed |
| Washington State Ferries | [mdb-283](https://mobilitydatabase.org/feeds/gtfs/mdb-283) | Not listed |
| Washington State Ferries | [mdb-1331](https://mobilitydatabase.org/feeds/gtfs/mdb-1331) | Not listed |

### Miami, FL (`miami-20261210`, 12 feeds)

| Agency | Feed | Terms |
|---|---|---|
| Brightline | [tld-4769](https://mobilitydatabase.org/feeds/gtfs/tld-4769) | Not listed |
| Brightline Trains LLC | [mdb-1126](https://mobilitydatabase.org/feeds/gtfs/mdb-1126) | Not listed |
| Broward County Transit | [mdb-3534](https://mobilitydatabase.org/feeds/gtfs/mdb-3534) | Not listed |
| City of Miami Beach | [mdb-2322](https://mobilitydatabase.org/feeds/gtfs/mdb-2322) | Not listed |
| City of Miami Gardens | [mdb-2323](https://mobilitydatabase.org/feeds/gtfs/mdb-2323) | Not listed |
| Hendry County Transit System | [tld-7914](https://mobilitydatabase.org/feeds/gtfs/tld-7914) | Not listed |
| LauderGO! Water Trolley | [ntd-44929](https://mobilitydatabase.org/feeds/gtfs/ntd-44929) | Not listed |
| Martin County Public Transit | [tld-4506](https://mobilitydatabase.org/feeds/gtfs/tld-4506) | Not listed |
| Miami-Dade Transit | [mdb-331](https://mobilitydatabase.org/feeds/gtfs/mdb-331) | Not listed |
| Palm Tran | [mdb-332](https://mobilitydatabase.org/feeds/gtfs/mdb-332) | Not listed |
| South Florida Regional Transportation Authority | [tld-492](https://mobilitydatabase.org/feeds/gtfs/tld-492) | Not listed |
| South Florida Regional Transportation Authority (Tri-Rail) | [mdb-3671](https://mobilitydatabase.org/feeds/gtfs/mdb-3671) | Not listed |

### Dallas-Fort Worth, TX (`dallasfortworth-20261209`, 8 feeds)

| Agency | Feed | Terms |
|---|---|---|
| City of Cleburne | [ntd-60113](https://mobilitydatabase.org/feeds/gtfs/ntd-60113) | Not listed |
| Dallas Area Rapid Transit (DART) | [mdb-152](https://mobilitydatabase.org/feeds/gtfs/mdb-152) | [license](https://www.dart.org/transitdata/legalnotices.asp) |
| Dallas Host Committee | [mdb-3218](https://mobilitydatabase.org/feeds/gtfs/mdb-3218) | Not listed |
| Denton County Transportation Authority (DCTA) | [mdb-151](https://mobilitydatabase.org/feeds/gtfs/mdb-151) | Not listed |
| Fort Worth Transit Authority | [mdb-885](https://mobilitydatabase.org/feeds/gtfs/mdb-885) | [license](https://ridetrinitymetro.org/gtfs-data/) |
| McKinney Avenue Transit Authority | [ntd-60133](https://mobilitydatabase.org/feeds/gtfs/ntd-60133) | Not listed |
| STAR Transit | [mdb-153](https://mobilitydatabase.org/feeds/gtfs/mdb-153) | Not listed |
| Trinity Metro | [mdb-2890](https://mobilitydatabase.org/feeds/gtfs/mdb-2890) | [license](https://ridetrinitymetro.org/gtfs-data/) |

### Chicago, IL (`chicago-20261209`, 7 feeds)

| Agency | Feed | Terms |
|---|---|---|
| Chicago Transit Authority (CTA) | [mdb-389](https://mobilitydatabase.org/feeds/gtfs/mdb-389) | Not listed |
| Chicago Water Taxi | [mdb-306](https://mobilitydatabase.org/feeds/gtfs/mdb-306) | Not listed |
| Metra | [mdb-2854](https://mobilitydatabase.org/feeds/gtfs/mdb-2854) | [license](https://metra.com/gtfs-realtime-api-key-request-license-agreement) |
| Pace Bus | [mdb-2347](https://mobilitydatabase.org/feeds/gtfs/mdb-2347) | Not listed |
| South Shore Line | [mdb-585](https://mobilitydatabase.org/feeds/gtfs/mdb-585) | Not listed |
| University of Chicago | [tld-4472](https://mobilitydatabase.org/feeds/gtfs/tld-4472) | Not listed |
| Valparaiso Transit | [mdb-620](https://mobilitydatabase.org/feeds/gtfs/mdb-620) | Not listed |

## Software in this repository

### overLIB

| Item | Value |
|---|---|
| Files | `*/graphs/div/overlib.js` |
| Version | overLIB 4.21 |
| Copyright | Copyright Erik Bosrup 1998-2004. All rights reserved. |
| License | The overLIB license agreement, at http://www.bosrup.com/web/overlib/ |

MATSim writes this file into its count output, and we keep it unchanged in the
examples. CC BY 4.0 does not apply to it. Do not remove or change its copyright notice.

### MATSim output

MATSim (GPL-2.0-or-later, https://www.matsim.org/) made the files in `graphs/` and
`matsim_output/`. These files are the output of the program, not a part of it.
