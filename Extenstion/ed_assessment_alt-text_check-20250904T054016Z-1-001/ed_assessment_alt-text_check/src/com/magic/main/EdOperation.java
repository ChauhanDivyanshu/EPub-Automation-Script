package com.magic.main;

import java.io.IOException;
import java.util.ArrayList;
import java.util.Scanner;

import org.apache.log4j.LogManager;
import org.apache.log4j.Logger;
import org.openqa.selenium.By;
import org.openqa.selenium.WebDriver;
import org.openqa.selenium.WebElement;

import com.magic.ed.EdPage;
import com.magic.utils.ExcelUtils;
import com.magic.utils.ExcelUtils2;
import com.magic.utils.SeleniumUtil;

public class EdOperation implements Constants {

	private static final Logger logger = LogManager.getLogger(EdOperation.class);
	private WebDriver driver;
	private EdPage edPage;
	int row=1;
	int row_tooltip=1;

	public EdOperation(WebDriver driver) {
		this.driver=driver;
	}

	private void createExcelFile() throws IOException, InterruptedException {
		ExcelUtils.createExcelFile(REPORT_FOLDER, REPORT_FILENAME, REPORT_SHEET1);
		ExcelUtils.getExcelFile(REPORT_FOLDER, REPORT_FILENAME);
		ExcelUtils.getSheet(REPORT_SHEET1);
		ExcelUtils.writeExcel(0, COL_A, "ActivityReference",  "grey");
		ExcelUtils.writeExcel(0, COL_B, "Assessment Name",  "grey");
		ExcelUtils.writeExcel(0, COL_C, "Question number",  "grey");
		ExcelUtils.writeExcel(0, COL_D, "Number of image found",  "grey");
		ExcelUtils.writeExcel(0, COL_E, "Blank Alt text check",  "grey");
		ExcelUtils.writeExcel(0, COL_F, "Blank Alt text found in images",  "grey");
		ExcelUtils.closeExcelFile(REPORT_FOLDER, REPORT_FILENAME);

		ExcelUtils.createExcelFile(REPORT_FOLDER, REPORT_FILE_TEST_ATTEMPT_AT_STUDENT, REPORT_SHEET1);
		ExcelUtils.getExcelFile(REPORT_FOLDER, REPORT_FILE_TEST_ATTEMPT_AT_STUDENT);
		ExcelUtils.getSheet(REPORT_SHEET1);
		ExcelUtils.writeExcel(0, COL_A, "Assessment ID", "grey");
		ExcelUtils.writeExcel(0, COL_B, "Assessment Name",  "grey");
		ExcelUtils.writeExcel(0, COL_C, "#Question", "grey");
		ExcelUtils.writeExcel(0, COL_D, "Item code on Ed", "grey");
		ExcelUtils.writeExcel(0, COL_E, "Tool Tip presence on Calc Buttons", "grey");
		ExcelUtils.closeExcelFile(REPORT_FOLDER, REPORT_FILE_TEST_ATTEMPT_AT_STUDENT);
	}

	public void startSerachOperationForGrade(String gradeName,ArrayList<String> guidList) throws InterruptedException, IOException {

		createExcelFile();
		edPage = new EdPage(driver);
		//edPage.showSearchField();
		
		ExcelUtils.getExcelFile(REPORT_FOLDER, REPORT_FILENAME);
		ExcelUtils.getSheet(REPORT_SHEET1);
		
		ExcelUtils2.getExcelFile(REPORT_FOLDER, REPORT_FILE_TEST_ATTEMPT_AT_STUDENT);
		ExcelUtils2.getSheet(REPORT_SHEET1);
		try {
//			for (int j =; j < guidList.size(); j++) {
//				int a = SeleniumUtil.waitForElementPresenceGetList(driver, By.xpath("//*[contains(text(),'Assessments')]"), 10).size();
//				logger.info("Assessment count :"+a);
//				
//				
//			}
			int a = SeleniumUtil.waitForElementPresenceGetList(driver, By.xpath("//*[contains(text(),'Assessments')]"), 10).size();
			logger.info("Assessment count :"+a);
			for (int i =1; i <=a; i++) {
				
				SeleniumUtil.waitForClickable(driver, By.xpath("(//*[contains(text(),'Assessments')])["+i+"]"), 10).click();
				String ab = SeleniumUtil.waitForClickable(driver, By.xpath("(//*[contains(text(),'Assessments')])["+i+"]"), 10).getText();
				logger.info("Assessment name :"+ab);
				
				int az = SeleniumUtil.waitForElementPresenceGetList(driver, By.xpath("//*[@data-testid=\"assessment-title\"]"), 10).size();
				logger.info("Assessment count :"+az);
				for (int j =1; j <=az; j++) {
					try {
						
					
					SeleniumUtil.waitForClickable(driver, By.xpath("(//*[@data-testid=\"assessment-title\"])["+j+"]"), 10).click();
					String abzx = SeleniumUtil.waitForClickable(driver, By.xpath("(//*[@data-testid=\"assessment-title\"])["+j+"]"), 10).getText();
					logger.info("Assessment name :"+abzx);
					
					SeleniumUtil.waitForVisibility(driver,By.xpath("(//*[@aria-label='More Options for "+abzx+"'])"), 20).click();
					edPage.openLinkInNewTab(1);
					//String refText=guidList.get(i);
					//ExcelUtils.writeExcel(row, COL_A, refText,  "");
					String assessmentName = SeleniumUtil.waitForClickable(driver, By.xpath("(//*[@data-testid=\"assessment-title\"])["+j+"]"), 10).getText();
					startNavigationOnQuestionPage(assessmentName);
					
					waitToPressEnter();
					//SeleniumUtil.waitForVisibility(driver,By.xpath("(//h3[contains(text(),'Assessments')])[2]"), 20).click();
					} catch (Exception e1) {
						logger.error("Exception",e1);
					}
		
			}
			}
		} catch (Exception e) {
			logger.error("Exception",e);
		}
		ExcelUtils.closeExcelFile(REPORT_FOLDER, REPORT_FILENAME);
		ExcelUtils2.closeExcelFile(REPORT_FOLDER, REPORT_FILE_TEST_ATTEMPT_AT_STUDENT);
	}

	private void startNavigationOnQuestionPage( String assessmentName) throws InterruptedException, IOException {
		int totalImageCount=0;
		Thread.sleep(5000);		//checking page fully loaded or not
		ArrayList<String> tabs = new ArrayList<String>(driver.getWindowHandles());
		if (tabs.size() > 1) {
			driver.switchTo().window(tabs.get(1));

			if(edPage.isAssessmentLaunched_NEW()) {
				int questionCount = edPage.getQuestionsCount();
				SeleniumUtil.isElementPresentTillTime(driver, By.xpath("//div[@class='slides-control']/div//img"), 10);
				logger.info("Question Count : "+questionCount);
				if(questionCount>0) {
					tooltip_check( assessmentName,questionCount);
				}
				for (int question = 1; question <= questionCount; question++) {
					ArrayList<String> listOfblank_Alttext_images=new ArrayList<>();
					//ExcelUtils.writeExcel(row, COL_A, refText,  "");
					ExcelUtils.writeExcel(row, COL_B, assessmentName, "");
					ExcelUtils.writeExcel(row,COL_C, String.valueOf(question),  "");
					By imgCountLocator=By.xpath("//div[@class='slides-control']/div[" + question + "]//img");
					if(SeleniumUtil.isElementPresent(driver, imgCountLocator)) {		//checking if any image present on this page
						int imageCount = driver.findElements(imgCountLocator).size();
						ExcelUtils.writeExcel(row, COL_D, String.valueOf(imageCount), "");
						totalImageCount+=imageCount;
						for (int img = 1; img <= imageCount; img++) {
							logger.info("Image >>>>>> " + img);
							By imgLocator = By.xpath("(//div[@class='slides-control']/div[" + question + "]//img)[" + img + "]");
							WebElement imgWbElement = driver.findElement(imgLocator);
							if (is_Alt_AttribtuePresent(imgWbElement)) {
								// logger.info("Alt attribute present");
								String alt = imgWbElement.getAttribute("alt");
								if(alt.isEmpty())
									listOfblank_Alttext_images.add(String.valueOf(img));
								//logger.info(imgWbElement.getAttribute("outerHTML"));
								//logger.info("Alt text "+img+" : " + alt);
							} else {
								logger.info("Alt attribute not found");
							}
						}
						if(listOfblank_Alttext_images.size()>0) {
							String blankAltTextlist=createString(listOfblank_Alttext_images);
							ExcelUtils.writeExcel(row, COL_E, "Fail",  "red");
							ExcelUtils.writeExcel(row, COL_F, blankAltTextlist, "red");
						}else {
							ExcelUtils.writeExcel(row, COL_E, "Pass",  "green");
							ExcelUtils.writeExcel(row, COL_F, "NA",  "green");
						}
					}else {
						logger.info("No image found");
						ExcelUtils.writeExcel(row, COL_D, "No Image found",  "green");
						ExcelUtils.writeExcel(row, COL_E, "NA", "green");
						ExcelUtils.writeExcel(row, COL_F, "NA", "green");
					}
					row++;
				}
			}else {
				logger.info("Page not loaded");
				ExcelUtils.writeExcel(row, COL_D, "Page not loaded",  "red");
			}
			driver.close();
			Thread.sleep(2000);
			driver.switchTo().window(tabs.get(0));
		}
		else {
			logger.info("Link does not launch in new tab");
			ExcelUtils.writeExcel(row, COL_D, "Link does not launch in new tab",  "red");
		}
		logger.info("total image found for assessment : "+totalImageCount);
	}


	private void tooltip_check(String assessment_name,int questionCount) throws IOException, InterruptedException {
		try {
			for (int question = 1; question <= questionCount; question++) {
				String item_code=edPage.getItemCode(question);
				//ExcelUtils2.writeExcel(row_tooltip, COL_A, guid, "");
				ExcelUtils2.writeExcel(row_tooltip, COL_B, assessment_name, "");
				ExcelUtils2.writeExcel(row_tooltip, COL_C, String.valueOf(question), "");
				ExcelUtils2.writeExcel(row_tooltip, COL_D, item_code, "");

				By keyboardInputLocator=By.xpath("//div[@class='slides-control']/div["+question+"]//div[@class='lrn-keyboard-holder']");

				if (SeleniumUtil.isElementPresent(driver, keyboardInputLocator)) {
					if (edPage.isCalcButtonTooltipPresent(question)) {
						ExcelUtils2.writeExcel(row_tooltip, COL_E, "Yes", "red");
					}
					else {
						ExcelUtils2.writeExcel(row_tooltip, COL_E, "No", "green");
					}
				}else {
					ExcelUtils2.writeExcel(row_tooltip, COL_E, "N/A", "");
				}
				row_tooltip++;
			}
		} catch (Exception e) {
			logger.error("Tool tip check exception",e);
			//ExcelUtils2.writeExcel(row_tooltip, COL_A, guid, "");
			ExcelUtils2.writeExcel(row_tooltip, COL_B, assessment_name, "");
			ExcelUtils2.writeExcel(row_tooltip++, COL_E, "Execute this ID again", "");
		}
	}

	private String createString(ArrayList<String> list) {
		String str = "";
		for (int i = 0; i < list.size(); i++) {
			if (i == 0) {
				str = list.get(i);
			} else if (i == list.size() - 1) {
				str = str + "," + list.get(i);
			} else {
				str = str + "," + list.get(i);
			}
		}
		return str;
	}

	private boolean is_Alt_AttribtuePresent(WebElement element) {
		Boolean result = false;
		try {
			//String value = element.getAttribute("alt");
			if (element.getAttribute("alt") != null) {
				result = true;
			}
		} catch (Exception e) {
			logger.info("Exception");
		}
		logger.info("alt attribute presence : "+result);
		return result;
	}
	public static void waitToPressEnter() {
		System.out.println(" Press Enter to start the script");
		new Scanner(System.in).nextLine();
		System.out.println("Loading............");
	}
}
