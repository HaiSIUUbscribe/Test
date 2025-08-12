namespace A07LDH_3Mien
{
    partial class AD22905LDHAI
    {
        /// <summary>
        /// Required designer variable.
        /// </summary>
        private System.ComponentModel.IContainer components = null;

        /// <summary>
        /// Clean up any resources being used.
        /// </summary>
        /// <param name="disposing">true if managed resources should be disposed; otherwise, false.</param>
        protected override void Dispose(bool disposing)
        {
            if (disposing && (components != null))
            {
                components.Dispose();
            }
            base.Dispose(disposing);
        }

        #region Windows Form Designer generated code

        /// <summary>
        /// Required method for Designer support - do not modify
        /// the contents of this method with the code editor.
        /// </summary>
        private void InitializeComponent()
        {
            this.components = new System.ComponentModel.Container();
            System.ComponentModel.ComponentResourceManager resources = new System.ComponentModel.ComponentResourceManager(typeof(AD22905LDHAI));
            this.groupBox1 = new System.Windows.Forms.GroupBox();
            this.groupBox2 = new System.Windows.Forms.GroupBox();
            this.listBoxAuFiles = new System.Windows.Forms.ListBox();
            this.btnPlay = new System.Windows.Forms.Button();
            this.btnPause = new System.Windows.Forms.Button();
            this.btnStop = new System.Windows.Forms.Button();
            this.btnFast = new System.Windows.Forms.Button();
            this.btnSlow = new System.Windows.Forms.Button();
            this.firt = new System.Windows.Forms.Button();
            this.previou = new System.Windows.Forms.Button();
            this.next = new System.Windows.Forms.Button();
            this.last = new System.Windows.Forms.Button();
            this.btnInsert = new System.Windows.Forms.Button();
            this.btnUpdate = new System.Windows.Forms.Button();
            this.btnRecord = new System.Windows.Forms.Button();
            this.btnDel = new System.Windows.Forms.Button();
            this.button14 = new System.Windows.Forms.Button();
            this.button15 = new System.Windows.Forms.Button();
            this.axWMP1 = new AxWMPLib.AxWindowsMediaPlayer();
            this.txtms = new System.Windows.Forms.TextBox();
            this.txtfile = new System.Windows.Forms.TextBox();
            this.txtpath = new System.Windows.Forms.TextBox();
            this.txtsize = new System.Windows.Forms.TextBox();
            this.txtext = new System.Windows.Forms.TextBox();
            this.txtlen = new System.Windows.Forms.TextBox();
            this.a07LDH_3MienDataSet1 = new A07LDH_3Mien.A07LDH_3MienDataSet1();
            this.aUDIOFILESBindingSource = new System.Windows.Forms.BindingSource(this.components);
            this.aUDIOFILESTableAdapter = new A07LDH_3Mien.A07LDH_3MienDataSet1TableAdapters.AUDIOFILESTableAdapter();
            this.txtDesc = new System.Windows.Forms.TextBox();
            this.groupBox1.SuspendLayout();
            this.groupBox2.SuspendLayout();
            ((System.ComponentModel.ISupportInitialize)(this.axWMP1)).BeginInit();
            ((System.ComponentModel.ISupportInitialize)(this.a07LDH_3MienDataSet1)).BeginInit();
            ((System.ComponentModel.ISupportInitialize)(this.aUDIOFILESBindingSource)).BeginInit();
            this.SuspendLayout();
            // 
            // groupBox1
            // 
            this.groupBox1.Controls.Add(this.txtDesc);
            this.groupBox1.Controls.Add(this.txtlen);
            this.groupBox1.Controls.Add(this.txtext);
            this.groupBox1.Controls.Add(this.txtsize);
            this.groupBox1.Controls.Add(this.txtpath);
            this.groupBox1.Controls.Add(this.txtfile);
            this.groupBox1.Controls.Add(this.txtms);
            this.groupBox1.Controls.Add(this.listBoxAuFiles);
            this.groupBox1.Location = new System.Drawing.Point(42, 51);
            this.groupBox1.Name = "groupBox1";
            this.groupBox1.Size = new System.Drawing.Size(333, 323);
            this.groupBox1.TabIndex = 0;
            this.groupBox1.TabStop = false;
            this.groupBox1.Text = "groupBox1";
            // 
            // groupBox2
            // 
            this.groupBox2.Controls.Add(this.axWMP1);
            this.groupBox2.Controls.Add(this.last);
            this.groupBox2.Controls.Add(this.next);
            this.groupBox2.Controls.Add(this.previou);
            this.groupBox2.Controls.Add(this.firt);
            this.groupBox2.Controls.Add(this.btnSlow);
            this.groupBox2.Controls.Add(this.btnFast);
            this.groupBox2.Controls.Add(this.btnStop);
            this.groupBox2.Controls.Add(this.btnPause);
            this.groupBox2.Controls.Add(this.btnPlay);
            this.groupBox2.Location = new System.Drawing.Point(405, 51);
            this.groupBox2.Name = "groupBox2";
            this.groupBox2.Size = new System.Drawing.Size(423, 323);
            this.groupBox2.TabIndex = 1;
            this.groupBox2.TabStop = false;
            this.groupBox2.Text = "groupBox2";
            // 
            // listBoxAuFiles
            // 
            this.listBoxAuFiles.DataSource = this.aUDIOFILESBindingSource;
            this.listBoxAuFiles.DisplayMember = "filename";
            this.listBoxAuFiles.FormattingEnabled = true;
            this.listBoxAuFiles.Location = new System.Drawing.Point(21, 39);
            this.listBoxAuFiles.Name = "listBoxAuFiles";
            this.listBoxAuFiles.Size = new System.Drawing.Size(132, 238);
            this.listBoxAuFiles.TabIndex = 0;
            this.listBoxAuFiles.ValueMember = "filepath";
            // 
            // btnPlay
            // 
            this.btnPlay.Location = new System.Drawing.Point(15, 191);
            this.btnPlay.Name = "btnPlay";
            this.btnPlay.Size = new System.Drawing.Size(66, 35);
            this.btnPlay.TabIndex = 0;
            this.btnPlay.Text = "play";
            this.btnPlay.UseVisualStyleBackColor = true;
            this.btnPlay.Click += new System.EventHandler(this.btnPlay_Click);
            // 
            // btnPause
            // 
            this.btnPause.Location = new System.Drawing.Point(101, 191);
            this.btnPause.Name = "btnPause";
            this.btnPause.Size = new System.Drawing.Size(54, 35);
            this.btnPause.TabIndex = 1;
            this.btnPause.Text = "pause";
            this.btnPause.UseVisualStyleBackColor = true;
            this.btnPause.Click += new System.EventHandler(this.btnPause_Click);
            // 
            // btnStop
            // 
            this.btnStop.Location = new System.Drawing.Point(170, 191);
            this.btnStop.Name = "btnStop";
            this.btnStop.Size = new System.Drawing.Size(66, 35);
            this.btnStop.TabIndex = 2;
            this.btnStop.Text = "stop";
            this.btnStop.UseVisualStyleBackColor = true;
            this.btnStop.Click += new System.EventHandler(this.btnStop_Click);
            // 
            // btnFast
            // 
            this.btnFast.Location = new System.Drawing.Point(242, 191);
            this.btnFast.Name = "btnFast";
            this.btnFast.Size = new System.Drawing.Size(66, 35);
            this.btnFast.TabIndex = 3;
            this.btnFast.Text = "faster";
            this.btnFast.UseVisualStyleBackColor = true;
            this.btnFast.Click += new System.EventHandler(this.btnFast_Click);
            // 
            // btnSlow
            // 
            this.btnSlow.Location = new System.Drawing.Point(327, 191);
            this.btnSlow.Name = "btnSlow";
            this.btnSlow.Size = new System.Drawing.Size(66, 35);
            this.btnSlow.TabIndex = 4;
            this.btnSlow.Text = "slower";
            this.btnSlow.UseVisualStyleBackColor = true;
            this.btnSlow.Click += new System.EventHandler(this.btnSlow_Click);
            // 
            // firt
            // 
            this.firt.Location = new System.Drawing.Point(34, 242);
            this.firt.Name = "firt";
            this.firt.Size = new System.Drawing.Size(66, 35);
            this.firt.TabIndex = 5;
            this.firt.Text = "first track";
            this.firt.UseVisualStyleBackColor = true;
            this.firt.Click += new System.EventHandler(this.firt_Click);
            // 
            // previou
            // 
            this.previou.Location = new System.Drawing.Point(127, 242);
            this.previou.Name = "previou";
            this.previou.Size = new System.Drawing.Size(66, 35);
            this.previou.TabIndex = 6;
            this.previou.Text = "previous";
            this.previou.UseVisualStyleBackColor = true;
            this.previou.Click += new System.EventHandler(this.previou_Click);
            // 
            // next
            // 
            this.next.Location = new System.Drawing.Point(226, 242);
            this.next.Name = "next";
            this.next.Size = new System.Drawing.Size(66, 35);
            this.next.TabIndex = 7;
            this.next.Text = "next track";
            this.next.UseVisualStyleBackColor = true;
            this.next.Click += new System.EventHandler(this.next_Click);
            // 
            // last
            // 
            this.last.Location = new System.Drawing.Point(318, 242);
            this.last.Name = "last";
            this.last.Size = new System.Drawing.Size(66, 35);
            this.last.TabIndex = 8;
            this.last.Text = "last track";
            this.last.UseVisualStyleBackColor = true;
            this.last.Click += new System.EventHandler(this.last_Click);
            // 
            // btnInsert
            // 
            this.btnInsert.Location = new System.Drawing.Point(63, 380);
            this.btnInsert.Name = "btnInsert";
            this.btnInsert.Size = new System.Drawing.Size(83, 58);
            this.btnInsert.TabIndex = 2;
            this.btnInsert.Text = "nạp file mới";
            this.btnInsert.UseVisualStyleBackColor = true;
            // 
            // btnUpdate
            // 
            this.btnUpdate.Location = new System.Drawing.Point(173, 380);
            this.btnUpdate.Name = "btnUpdate";
            this.btnUpdate.Size = new System.Drawing.Size(88, 58);
            this.btnUpdate.TabIndex = 3;
            this.btnUpdate.Text = "sửa thông tin";
            this.btnUpdate.UseVisualStyleBackColor = true;
            this.btnUpdate.Click += new System.EventHandler(this.btnUpdate_Click);
            // 
            // btnRecord
            // 
            this.btnRecord.Location = new System.Drawing.Point(276, 380);
            this.btnRecord.Name = "btnRecord";
            this.btnRecord.Size = new System.Drawing.Size(86, 58);
            this.btnRecord.TabIndex = 4;
            this.btnRecord.Text = "Ghi âm";
            this.btnRecord.UseVisualStyleBackColor = true;
            // 
            // btnDel
            // 
            this.btnDel.Location = new System.Drawing.Point(386, 380);
            this.btnDel.Name = "btnDel";
            this.btnDel.Size = new System.Drawing.Size(88, 58);
            this.btnDel.TabIndex = 5;
            this.btnDel.Text = "xoá file";
            this.btnDel.UseVisualStyleBackColor = true;
            // 
            // button14
            // 
            this.button14.Location = new System.Drawing.Point(553, 380);
            this.button14.Name = "button14";
            this.button14.Size = new System.Drawing.Size(88, 58);
            this.button14.TabIndex = 6;
            this.button14.Text = "đóng form";
            this.button14.UseVisualStyleBackColor = true;
            // 
            // button15
            // 
            this.button15.Location = new System.Drawing.Point(701, 380);
            this.button15.Name = "button15";
            this.button15.Size = new System.Drawing.Size(88, 58);
            this.button15.TabIndex = 7;
            this.button15.Text = "thoát";
            this.button15.UseVisualStyleBackColor = true;
            // 
            // axWMP1
            // 
            this.axWMP1.DataBindings.Add(new System.Windows.Forms.Binding("URL", this.aUDIOFILESBindingSource, "filepath", true));
            this.axWMP1.Enabled = true;
            this.axWMP1.Location = new System.Drawing.Point(20, 24);
            this.axWMP1.Name = "axWMP1";
            this.axWMP1.OcxState = ((System.Windows.Forms.AxHost.State)(resources.GetObject("axWMP1.OcxState")));
            this.axWMP1.Size = new System.Drawing.Size(372, 155);
            this.axWMP1.TabIndex = 9;
            // 
            // txtms
            // 
            this.txtms.DataBindings.Add(new System.Windows.Forms.Binding("Text", this.aUDIOFILESBindingSource, "ms", true));
            this.txtms.Location = new System.Drawing.Point(211, 56);
            this.txtms.Name = "txtms";
            this.txtms.Size = new System.Drawing.Size(88, 20);
            this.txtms.TabIndex = 1;
            // 
            // txtfile
            // 
            this.txtfile.DataBindings.Add(new System.Windows.Forms.Binding("Text", this.aUDIOFILESBindingSource, "filename", true));
            this.txtfile.Location = new System.Drawing.Point(211, 98);
            this.txtfile.Name = "txtfile";
            this.txtfile.Size = new System.Drawing.Size(88, 20);
            this.txtfile.TabIndex = 2;
            // 
            // txtpath
            // 
            this.txtpath.DataBindings.Add(new System.Windows.Forms.Binding("Text", this.aUDIOFILESBindingSource, "filepath", true));
            this.txtpath.Location = new System.Drawing.Point(211, 136);
            this.txtpath.Name = "txtpath";
            this.txtpath.Size = new System.Drawing.Size(88, 20);
            this.txtpath.TabIndex = 3;
            // 
            // txtsize
            // 
            this.txtsize.DataBindings.Add(new System.Windows.Forms.Binding("Text", this.aUDIOFILESBindingSource, "size", true));
            this.txtsize.Location = new System.Drawing.Point(211, 180);
            this.txtsize.Name = "txtsize";
            this.txtsize.Size = new System.Drawing.Size(88, 20);
            this.txtsize.TabIndex = 4;
            // 
            // txtext
            // 
            this.txtext.DataBindings.Add(new System.Windows.Forms.Binding("Text", this.aUDIOFILESBindingSource, "ext", true));
            this.txtext.Location = new System.Drawing.Point(211, 217);
            this.txtext.Name = "txtext";
            this.txtext.Size = new System.Drawing.Size(88, 20);
            this.txtext.TabIndex = 5;
            // 
            // txtlen
            // 
            this.txtlen.DataBindings.Add(new System.Windows.Forms.Binding("Text", this.aUDIOFILESBindingSource, "length", true));
            this.txtlen.Location = new System.Drawing.Point(211, 250);
            this.txtlen.Name = "txtlen";
            this.txtlen.Size = new System.Drawing.Size(88, 20);
            this.txtlen.TabIndex = 6;
            // 
            // a07LDH_3MienDataSet1
            // 
            this.a07LDH_3MienDataSet1.DataSetName = "A07LDH_3MienDataSet1";
            this.a07LDH_3MienDataSet1.SchemaSerializationMode = System.Data.SchemaSerializationMode.IncludeSchema;
            // 
            // aUDIOFILESBindingSource
            // 
            this.aUDIOFILESBindingSource.DataMember = "AUDIOFILES";
            this.aUDIOFILESBindingSource.DataSource = this.a07LDH_3MienDataSet1;
            // 
            // aUDIOFILESTableAdapter
            // 
            this.aUDIOFILESTableAdapter.ClearBeforeFill = true;
            // 
            // txtDesc
            // 
            this.txtDesc.DataBindings.Add(new System.Windows.Forms.Binding("Text", this.aUDIOFILESBindingSource, "description", true));
            this.txtDesc.Location = new System.Drawing.Point(211, 287);
            this.txtDesc.Name = "txtDesc";
            this.txtDesc.Size = new System.Drawing.Size(88, 20);
            this.txtDesc.TabIndex = 7;
            // 
            // AD22905LDHAI
            // 
            this.AutoScaleDimensions = new System.Drawing.SizeF(6F, 13F);
            this.AutoScaleMode = System.Windows.Forms.AutoScaleMode.Font;
            this.ClientSize = new System.Drawing.Size(935, 450);
            this.Controls.Add(this.button15);
            this.Controls.Add(this.button14);
            this.Controls.Add(this.btnDel);
            this.Controls.Add(this.btnRecord);
            this.Controls.Add(this.btnUpdate);
            this.Controls.Add(this.btnInsert);
            this.Controls.Add(this.groupBox2);
            this.Controls.Add(this.groupBox1);
            this.Name = "AD22905LDHAI";
            this.Text = "Form1";
            this.Load += new System.EventHandler(this.AD22905LDHAI_Load);
            this.groupBox1.ResumeLayout(false);
            this.groupBox1.PerformLayout();
            this.groupBox2.ResumeLayout(false);
            ((System.ComponentModel.ISupportInitialize)(this.axWMP1)).EndInit();
            ((System.ComponentModel.ISupportInitialize)(this.a07LDH_3MienDataSet1)).EndInit();
            ((System.ComponentModel.ISupportInitialize)(this.aUDIOFILESBindingSource)).EndInit();
            this.ResumeLayout(false);

        }

        #endregion

        private System.Windows.Forms.GroupBox groupBox1;
        private System.Windows.Forms.ListBox listBoxAuFiles;
        private System.Windows.Forms.GroupBox groupBox2;
        private System.Windows.Forms.Button btnPause;
        private System.Windows.Forms.Button btnPlay;
        private System.Windows.Forms.Button last;
        private System.Windows.Forms.Button next;
        private System.Windows.Forms.Button previou;
        private System.Windows.Forms.Button firt;
        private System.Windows.Forms.Button btnSlow;
        private System.Windows.Forms.Button btnFast;
        private System.Windows.Forms.Button btnStop;
        private System.Windows.Forms.Button btnInsert;
        private System.Windows.Forms.Button btnUpdate;
        private System.Windows.Forms.Button btnRecord;
        private System.Windows.Forms.Button btnDel;
        private System.Windows.Forms.Button button14;
        private System.Windows.Forms.Button button15;
        private AxWMPLib.AxWindowsMediaPlayer axWMP1;
        private System.Windows.Forms.TextBox txtlen;
        private System.Windows.Forms.TextBox txtext;
        private System.Windows.Forms.TextBox txtsize;
        private System.Windows.Forms.TextBox txtpath;
        private System.Windows.Forms.TextBox txtfile;
        private System.Windows.Forms.TextBox txtms;
        private A07LDH_3MienDataSet1 a07LDH_3MienDataSet1;
        private System.Windows.Forms.BindingSource aUDIOFILESBindingSource;
        private A07LDH_3MienDataSet1TableAdapters.AUDIOFILESTableAdapter aUDIOFILESTableAdapter;
        private System.Windows.Forms.TextBox txtDesc;
    }
}